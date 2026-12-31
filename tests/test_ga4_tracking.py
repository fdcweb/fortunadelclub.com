import html
import json
import re
import shutil
import subprocess
import tempfile
import threading
import unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CHROMIUM = shutil.which("chromium-browser") or shutil.which("chromium")

CASES = {
    "lotis": "https://www.lotteryagent.kerala.gov.in/result/public/",
    "lotis_no_slash": "https://www.lotteryagent.kerala.gov.in/result/public",
    "lotis_no_slash_query": "https://www.lotteryagent.kerala.gov.in/result/public?draw=111#results",
    "lotis_query_fragment": "https://www.lotteryagent.kerala.gov.in/result/public/?draw=111#results",
    "lotis_descendant": "https://www.lotteryagent.kerala.gov.in/result/public/archive/111?view=1#draw",
    "myrajshree": "https://www.myrajshree.com/results",
    "myrajshree_root": "https://myrajshree.com/results",
    "goa": "https://statelotteries.goa.gov.in/results",
    "kerala": "https://statelottery.kerala.gov.in/index.php/lottery-result-view",
    "unrelated": "https://example.com/results",
    "lookalike_suffix": "https://www.lotteryagent.kerala.gov.in.example.com/result/public/",
    "lookalike_prefix": "https://evil.lotteryagent.kerala.gov.in/result/public/",
    "lotis_http": "http://www.lotteryagent.kerala.gov.in/result/public/",
    "lotis_other_path": "https://www.lotteryagent.kerala.gov.in/result/publicity",
    "lotis_root": "https://www.lotteryagent.kerala.gov.in/",
    "legacy_lookalike": "https://statelottery.kerala.gov.in.example.com/results",
    "legacy_in_query": "https://example.com/?next=https://statelottery.kerala.gov.in/",
    "malformed": "https://[invalid",
    "whatsapp": "https://wa.me/919645049039?text=Hello",
    "community": "https://chat.whatsapp.com/example",
}


class FixtureHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/assets/ga4.js":
            content = (ROOT / "assets" / "ga4.js").read_bytes()
            content_type = "application/javascript"
        elif self.path == "/":
            content = self.fixture().encode()
            content_type = "text/html; charset=utf-8"
        else:
            self.send_error(404)
            return
        self.send_response(200)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Security-Policy", "default-src 'none'; script-src 'self' 'unsafe-inline'; connect-src 'none'")
        self.end_headers()
        self.wfile.write(content)

    def log_message(self, format, *args):
        pass

    @staticmethod
    def fixture():
        return """<!doctype html><title>GA4 tracking fixture</title>
<script>window.testErrors=[]; window.addEventListener('error', e => testErrors.push(e.message));</script>
<script src="/assets/ga4.js"></script><body><pre id="results"></pre>
<script>
const cases = CASES;
let events = [];
window.gtag = (...args) => events.push(args);
let preventedBeforeInterceptor;
document.addEventListener('click', event => {
  preventedBeforeInterceptor = event.defaultPrevented;
  event.preventDefault();
});
const results = {};
for (const [name, href] of Object.entries(cases)) {
  const anchor = document.createElement('a');
  anchor.setAttribute('href', href);
  anchor.dataset.ctaPosition = 'after-hero';
  anchor.dataset.lotteryType = 'kerala';
  anchor.dataset.drawType = 'br107';
  anchor.dataset.drawCode = 'BR107';
  anchor.dataset.enquiryType = 'information';
  const span = document.createElement('span');
  anchor.appendChild(span);
  document.body.appendChild(anchor);
  events = [];
  preventedBeforeInterceptor = null;
  span.dispatchEvent(new MouseEvent('click', {bubbles: true, cancelable: true}));
  results[name] = {events, preventedBeforeInterceptor};
  anchor.remove();
}
document.getElementById('results').textContent = JSON.stringify({results, errors: testErrors});
</script></body>""".replace("CASES", json.dumps(CASES))


@unittest.skipUnless(CHROMIUM, "Chromium is required for GA4 browser regression tests")
class Ga4TrackingTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        server = ThreadingHTTPServer(("127.0.0.1", 0), FixtureHandler)
        thread = threading.Thread(target=server.serve_forever, daemon=True)
        thread.start()
        try:
            cls.page_url = f"http://127.0.0.1:{server.server_port}/"
            with tempfile.TemporaryDirectory(prefix="fdc-ga4-test-") as profile:
                result = subprocess.run(
                    [CHROMIUM, "--headless", "--no-sandbox", "--disable-gpu",
                     "--disable-dev-shm-usage", "--disable-background-networking",
                     "--no-first-run", f"--user-data-dir={profile}",
                     "--host-resolver-rules=MAP * ~NOTFOUND, EXCLUDE localhost, EXCLUDE 127.0.0.1",
                     "--dump-dom", cls.page_url],
                    capture_output=True, text=True, timeout=30, check=True,
                )
            match = re.search(r'<pre id="results">(.*?)</pre>', result.stdout, re.DOTALL)
            if not match:
                raise AssertionError(f"Browser did not return tracking results: {result.stderr}")
            data = json.loads(html.unescape(match.group(1)))
            if data["errors"]:
                raise AssertionError(f"JavaScript errors: {data['errors']}")
            cls.results = data["results"]
        finally:
            server.shutdown()
            server.server_close()
            thread.join(timeout=5)

    def test_official_links_emit_one_event_with_existing_parameters(self):
        for name in ("lotis", "lotis_no_slash", "lotis_no_slash_query", "lotis_query_fragment",
                     "lotis_descendant", "myrajshree", "myrajshree_root", "goa", "kerala"):
            with self.subTest(name=name):
                self.assertEqual(self.results[name]["events"], [[
                    "event", "official_result_click",
                    {"page_location": self.page_url, "page_title": "GA4 tracking fixture",
                     "outbound_url": CASES[name]},
                ]])

    def test_unrelated_or_invalid_links_do_not_emit_official_events(self):
        for name in ("unrelated", "lookalike_suffix", "lookalike_prefix", "lotis_http",
                     "lotis_other_path", "lotis_root", "legacy_lookalike", "legacy_in_query", "malformed"):
            with self.subTest(name=name):
                self.assertEqual(self.results[name]["events"], [])

    def test_whatsapp_events_remain_unchanged(self):
        direct = self.results["whatsapp"]["events"]
        self.assertEqual(direct, [["event", "whatsapp_click", {
            "page_location": self.page_url, "page_title": "GA4 tracking fixture",
            "CTA_position": "after-hero", "lottery_type": "kerala", "draw_type": "br107",
            "draw_code": "BR107", "enquiry_type": "information",
        }]])
        community = self.results["community"]["events"]
        self.assertEqual(community, [["event", "whatsapp_community_click", {
            "page_location": self.page_url, "page_title": "GA4 tracking fixture",
            "CTA_position": "after-hero", "lottery_type": "kerala", "draw_type": "br107",
            "community_url": CASES["community"],
        }]])

    def test_tracking_does_not_cancel_navigation(self):
        for name, result in self.results.items():
            with self.subTest(name=name):
                self.assertFalse(result["preventedBeforeInterceptor"])


if __name__ == "__main__":
    unittest.main()
