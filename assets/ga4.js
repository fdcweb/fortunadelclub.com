(function () {
  const measurementId = 'G-G79CKSSW2H';
  if (window.gtag) return;
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);} 
  window.gtag = window.gtag || gtag;

  const gtagScript = document.createElement('script');
  gtagScript.async = true;
  gtagScript.src = `https://www.googletagmanager.com/gtag/js?id=${measurementId}`;
  document.head.appendChild(gtagScript);

  const inline = document.createElement('script');
  inline.text = `window.dataLayer = window.dataLayer || [];\nfunction gtag(){dataLayer.push(arguments);}\ngtag('js', new Date());\ngtag('config', '${measurementId}');`;
  document.head.appendChild(inline);

  // Click tracking for WhatsApp CTAs, phone links, email links and official result outbound links
  function safeGtagEvent(name, params) {
    try {
      if (window.gtag) {
        window.gtag('event', name, params);
        // console.log('gtag event', name, params);
      }
    } catch (e) {
      console.warn('gtag error', e);
    }
  }

  document.addEventListener('click', function (ev) {
    try {
      var el = ev.target && ev.target.closest ? ev.target.closest('a') : null;
      if (!el) return;
      var href = el.getAttribute('href') || '';

      // WhatsApp links are detected from validated hostnames so every direct
      // enquiry button can be tracked consistently, regardless of CSS class.
      var parsed;
      try {
        parsed = new URL(href, location.href);
      } catch (e) {
        parsed = null;
      }
      if (parsed) {
        var hostname = parsed.hostname.toLowerCase();
        var isCommunity = hostname === 'chat.whatsapp.com';
        var isDirect =
          (hostname === 'wa.me' && /^\/919645049039(?:\/)?$/.test(parsed.pathname)) ||
          (hostname === 'api.whatsapp.com' &&
            /^\/send\/?$/.test(parsed.pathname) &&
            parsed.searchParams.get('phone') === '919645049039');

        if (isCommunity) {
          safeGtagEvent('whatsapp_community_click', {
            page_location: location.href,
            page_title: document.title,
            CTA_position: el.dataset.ctaPosition || 'community',
            lottery_type: el.dataset.lotteryType || '',
            draw_type: el.dataset.drawType || '',
            community_url: parsed.href
          });
          return;
        }
        if (isDirect) {
          var directParams = {
            page_location: location.href,
            page_title: document.title,
            CTA_position: el.dataset.ctaPosition || (el.classList.contains('wa-floating') ? 'floating' : (el.classList.contains('btn-wa') ? 'inline' : 'footer')),
            lottery_type: el.dataset.lotteryType || '',
            draw_type: el.dataset.drawType || '',
            enquiry_type: el.dataset.enquiryType || 'information'
          };
          if (el.dataset.drawCode) directParams.draw_code = el.dataset.drawCode;
          safeGtagEvent('whatsapp_click', directParams);
          return;
        }
      }

      // Telephone clicks (tel:)
      if (href.indexOf('tel:') === 0) {
        var tel = href.replace('tel:', '');
        safeGtagEvent('phone_click', { page_location: location.href, page_title: document.title, telephone: tel });
        return;
      }

      // Email clicks (mailto:)
      if (href.indexOf('mailto:') === 0) {
        var mail = href.replace('mailto:', '');
        safeGtagEvent('email_click', { page_location: location.href, page_title: document.title, email: mail });
        return;
      }

      // Official result outbound clicks
      var officialDomains = ['myrajshree.com', 'statelotteries.goa.gov.in', 'statelottery.kerala.gov.in'];
      var isOfficialDomain = parsed && officialDomains.some(function (domain) {
        return hostname === domain || hostname.endsWith('.' + domain);
      });
      var isLotisResult = parsed && parsed.protocol === 'https:' &&
        hostname === 'www.lotteryagent.kerala.gov.in' &&
        /^\/result\/public(?:\/|$)/.test(parsed.pathname);
      if (isOfficialDomain || isLotisResult) {
        safeGtagEvent('official_result_click', { page_location: location.href, page_title: document.title, outbound_url: href });
        return;
      }
    } catch (e) {
      // non-fatal
      // console.warn('click-tracking error', e);
    }
  }, false);

})();
