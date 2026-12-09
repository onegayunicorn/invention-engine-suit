// SSIPH - Server-Side Include Placeholders
(function() {
    const sponsorMethod = '[data-method="main_sponsor_ssiph"]';
    const publicLoader = document.querySelector('script[data-main-sponsor-loader]');
    const loadingPublicSponsor = publicLoader && document.currentScript === publicLoader;
    const selector = loadingPublicSponsor
        ? '.ssiph' + sponsorMethod
        : '.ssiph[data-method]' + (publicLoader ? ':not(' + sponsorMethod + ')' : '');
    const placeholders = query(selector + ':not(.loading)');
    if (!placeholders.length) return;

    const payload = {};
    placeholders.forEach(function(el) {
        el.classList.add('loading');
        const options = {};
        for (const key in el.dataset) {
            if (key !== 'method' && key !== 'ssiphKeepFallback') {
                options[key] = el.dataset[key];
            }
        }
        payload[el.id] = { method: el.dataset.method, options: options };
    });

    function ssiph_clear_loading() {
        placeholders.forEach(function(el) {
            el.classList.remove('loading');
        });
    }

    const ssiph_debug_query = String(window.DEBUG_PARAMS || '').replace(/^[?&]+/, '');
    const ssiph_url = '/api/ssiph/' + (ssiph_debug_query ? '?' + ssiph_debug_query : '');
    xhr_post(ssiph_url, JSON.stringify(payload), function(response) {
        let data;
        try {
            data = JSON.parse(response);
        } catch (e) {
            ssiph_clear_loading();
            return;
        }
        const replaced_ids = [];
        for (const el of placeholders) {
            const id = el.id;
            if (!el.isConnected) continue;
            if (!Object.hasOwn(data ?? {}, id)) {
                el.classList.remove('loading');
                continue;
            }
            // An empty fragment means "drop this slot" for per-item NSFW placeholders,
            // but a placeholder that shipped server-rendered fallback content keeps it
            // instead of losing the whole section.
            if (!data[id] && el.dataset.ssiphKeepFallback && el.innerHTML.trim()) {
                el.classList.remove('loading');
                continue;
            }
            el.outerHTML = data[id];
            replaced_ids.push(id);
        }
        if (!replaced_ids.length) return;
        // Save buttons and ratings in the injected markup missed the one-shot
        // enrichment pass that ran while this request was still in flight.
        if (!loadingPublicSponsor && typeof hydrate_page_user_state === 'function' && window.USER) {
            hydrate_page_user_state();
        }
        document.dispatchEvent(new CustomEvent('ssiph:loaded', { detail: { ids: replaced_ids } }));
    }, function() {
        ssiph_clear_loading();
    });
})();
