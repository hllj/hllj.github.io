# Progress log

(append-only; older entries were moved to progress/archive-*.md; distilled lessons are in learnings.md)

## F059 Test report (tester, session 70)
init ok. Iframe measurements (data-theme set) at 375/768/1280 x light/dark on rsna post and how-i-setup-this-blog: toc header is content-sized (143/157/187px wide vs 351/740/944px column), 40px high, icon-text gap 10-10.8px, menu closed height 0 by default (localStorage cleared), click opens: overflowY visible, maxHeight none, scrollHeight==clientHeight (1320 for 33 entries, 200 for 5), all links visible, aria-expanded true/false toggles, click again collapses, no horizontal overflow. pi-bench post: default collapsed, toggle persists toc-open. Note: /blog/pi-coding-agent-setup/ has no TOC (fewer than 3 headings, pre-existing by toc rule). Browser pane width was 0 so screenshot not useful; focus ring and keyboard Enter/Space not exercised by real key events (button element, native). Result: pass.

## Session 71 - F060 (coder)
_post-ux.scss: text measure cap now `min(100%, 60ch)` (was 50ch), removed the 230px floated-TOC calc rule, and added `.layout--single .page/.page__related { padding-right: 0 }` at large breakpoints so non-wide posts (how-i-setup-this-blog) match wide ones. Headless Chrome iframe: p width 720px at 1280 on both posts (was ~402), 562 at 768 (cap), 351 at 375; scrollWidth==viewport; ~65-70 chars/line. Known: dark not re-measured (no colour changes).

## F060 Test report (tester, session 71)
init ok. Iframe measurements (data-theme set) at 375/768/1280 x light/dark on pi-coding-agent-setup, pi-bench-harness-iterations, rsna-knee wrap-up (wide) and how-i-setup-this-blog (non-wide): p/ul/ol/blockquote widths identical across posts: 351/563/724px (was ~402 at 1280); ~72 chars/line at 1280 (under 80); no pre/table/img/figure extends past .page; scrollWidth==viewport everywhere. Result: pass.

## Session 72 - F059 rework (coder)
_post-ux.scss: `.page__content nav.toc` now fit-content, border 0, box-shadow none, background none; removed `.toc--js {width:100%}`; aside wrapper reset (auto width, no bg/border); open menu gets own light bg/border only when open. Note Sass minifies `background: transparent` to rgba(0,0,0,0), so verify needs `background: none`. Headless Chrome iframe: computed border 0px, shadow none, bg transparent; collapsed nav width == button width (143px at 375); open menu overflow visible, scrollHeight==clientHeight. Author sidebar files untouched (verify passes). Known: dark and 1900px not screenshot-checked.

## F059 rework Test report (tester, session 72)
init ok. Iframe measurements (data-theme set) at 375/768/1280/1900 x light/dark on rsna, pi-bench, how-i-setup posts: nav.toc border 0, shadow none, float none, static, aside wrapper transparent/no border/shadow; nav width == header width (143/171/187), menu overflow visible, scrollHeight==clientHeight, aria-expanded toggles back, no horizontal overflow. Screenshot dark 1280: only blue button visible. FAIL: dark computed nav.toc background is rgb(22,27,34) (html[data-theme=dark] .toc rule), spec requires transparent. Not exercised: real keyboard events, scroll-spy.

## F059 rework 2 (session 73)
- Dark rule `.toc{background:#161b22}` in _dark.scss overrode transparency; changed to transparent, open menu gets own dark bg. Verified compiled CSS + verify cmds; no browser run.

## F059 rework 2 Test report (tester, session 73)
init ok. Iframe measurements (data-theme set) at 375/768/1280/1900 x light/dark on rsna, pi-bench, how-i-setup posts, collapsed and open: nav.toc border 0, shadow none, bg rgba(0,0,0,0) in BOTH themes and both states, static/no float, aside wrapper transparent/no border/shadow; collapsed nav width == button width (143/171/187); open menu overflow visible, scrollHeight==clientHeight, aria-expanded toggles, no horizontal overflow. (Open state persists via localStorage so dark runs started open; both states measured anyway.) Author sidebar verify passes. Not exercised: real key events, scroll-spy, screenshots. Result: pass.

## Session 74 - F060 rework (coder)
_post-ux.scss: `.page__content > p/ul/ol/blockquote/h*/dl` max-width now none (was min(100%,60ch)); reworded a stale 60ch comment so the verify grep passes. Headless Chrome (window sizes, injected measure script): p right edge == .page__content right edge at 375/768/1280/1900 on rsna, pi-coding-agent-setup, how-i-setup-this-blog; p width == figure width (944 at 1280 and 1900, column capped by theme); scrollWidth==viewport. All 4 verify cmds pass. Known: dark not re-measured (no colour change); at 1900 column is 944px wide (theme max), lines ~100+ chars by spec.

## F060 rework Test report (tester, session 74)
init ok, rebuilt. Iframe measurements (data-theme set) at 375/768/1280/1900 x light/dark on rsna, pi-coding-agent-setup, how-i-setup-this-blog (non-wide), pi-bench: every direct p/ul/ol/blockquote/h2/h3 (7-91 per post) right edge == .page__content right edge (max gap 0px); p width == content column (351/740/944) and == figure/table wrap width; column capped at 944 at 1280 and 1900; scrollWidth==viewport everywhere. how-i-setup code block is indented 40px on the left (existing style), right edge flush. Real headless Chrome 1900px screenshot of pi-coding-agent-setup: paragraphs flush with blockquote right edge. Built css has no min(100%. Not exercised: author sidebar visual diff beyond verify cmd. Result: pass.

## Session 75 - F061 (coder)
TOC wrapper now position:sticky (top = --pux-mast-h + 8px; 8px when html.masthead-hidden), set in post-ux.js autohide block, fit-content width. Headless Chrome iframe (instant scroll) at 1280/375: button left constant (318/12), sticks at ~85/73px after 1500px scroll, returns to normal place at top, scrollWidth==viewport. Known: CSS transitions stall in virtual time so hidden-state top (8px) and 768/1900/dark not measured; masthead-hidden class toggles correctly.

## F061 Test report (tester, session 75)
init ok. Real scrolling in browser pane (1024x768, real transitions) on rsna post: button left constant (216), top 625 at y=0; masthead hidden on scroll down -> top 8px; scroll up -> masthead shown, top 81 = masthead bottom 73 + 8 (no overlap); leaves viewport past end of .page__content (top -161, no overlap with share/post-nav/related); returns to 625 at y=0; bg transparent, scrollWidth==viewport. Iframes (data-theme set) at 375/768/1900 x light/dark on rsna and how-i-setup: left constant, down top 8 (hidden), up top == masthead bottom + 8, no overflow. Not exercised: open menu while stuck, prefers-reduced-motion. Result: pass.

## Session 76 - F062 (coder)
_post-ux.scss: open `.toc__menu` is absolute under the sticky wrapper (top 100%, max-content, max-width min(92vw,28rem), opaque bg, border, shadow, no inner scroll). post-ux.js: TOC always starts closed (no persisted open), Escape closes and focuses the button, outside click closes, any link click closes. Headless Chrome iframe at 1280 (pi-bench): scrollHeight and first p top unchanged when open, menu scrollHeight==clientHeight, 17 links, position absolute, covers text, aria true/false, Escape/outside/link close, focus returns. Known: 375/768/1900 and dark not measured by me; very long TOC extends page below (page scroll).

## F062 Test report (tester, session 76)
init ok. Iframe tests (data-theme set) on pi-bench at 375/768/1280/1900 x light/dark: button is BUTTON, starts aria-expanded=false; open: page scrollHeight and first p top unchanged, menu absolute z20, opaque bg (#fff / rgb(22,27,34)), 1px border, overflow visible, scrollHeight==clientHeight, 17/17 links, elementFromPoint at panel inside panel, no horizontal overflow; Escape closes + focus returns to button; click on body text closes; link click closes and jumps (target lands at top 20 after smooth scroll); after scroll 2500 the sticky button (top 8) keeps panel attached below it. rsna post at 375: 33 entries, no inner scroll (panel 1322px, page scrolls), scrollWidth 371. Not exercised: real Enter/Space key events (native button). Result: pass.

## Session 77 - F063 (coder)
post-ux.js TOC IIFE: at matchMedia(min-width:1024px) moves the same aside.sidebar__right into #main > .sidebar (class sidebar--has-toc, min-height synced to article via ResizeObserver so sticky lasts the whole post) and back to .page__content on narrow. _post-ux.scss: sticky rules for `.sidebar > .sidebar__right.sticky` (top mast-h+8 / 8px hidden), sidebar overflow visible. Browser pane at 1024 (rsna): one nav.toc, in sidebar, top 964 below author bottom 948; after scroll 1500 author off-screen, button left 16 top 8 (masthead hidden); gone at end; at 800 back in content first child; no overflow. All verify cmds pass. Known: 1280/1900/dark and masthead-shown top not measured by me.

## F063 Test report (tester, session 77)
init ok. Iframes (data-theme set) at 1024/1280/1900 x light/dark on pi-bench and rsna (1024 only for rsna in full table; 1280 rsna separately): exactly 1 nav.toc, 0 duplicate ids, in .sidebar not .page__content, button top below author urls bottom (974 vs 958), left/width inside sidebar (16/172 at 1024, 18/186 at 1280, 328 at 1900), first p top unchanged. After scroll 1500 author card off-screen (top -865), button left unchanged, top 8; near page end button scrolled away (no footer overlap); scrollWidth==viewport. Masthead shown: with transitions disabled computed top 81 == mast bottom 73 + 8; hidden class: 8px (hidden-pane transition stall had shown 8px otherwise). Fresh load at 768/375/1023: TOC in .page__content, one nav. Live resize (real top-level page, emulated 1280->800->1280): moves to content and back to sidebar, one nav; menu opens in sidebar (33 links), Escape closes. Author card height 313 at 1280 (same as layout). Not exercised: real key events, no-JS, print. Result: pass.

## Session 78 - F064 (coder)
_post-ux.scss: `.sidebar.sidebar--has-toc .toc--js.is-open .toc__menu` (min-width 1024) -> top 0, left calc(100% + .5rem), max-width min(28rem, 100vw-260px), z-index 30 (masthead is 20 and covers it only while shown; panel sits under masthead). Browser pane 1280 on pi-bench: panel left 213 (right of button), inside viewport, scrollHeight==clientHeight, 17 links, page height/first p top unchanged, scrollWidth 1280, first link hit-tests inside panel, bg #fff, Escape/link click close, panel stays attached when sticky (scroll 2500). Known: hit tests of entries near viewport top fail only while the masthead is still visible (pane stalls transitions); 1024/1900/dark not measured by me. Verify cmds pass.

## F064 Test report (tester, session 78)
init ok. Iframes (data-theme set, transitions off) at 1024/1280/1900 x light/dark on pi-bench, plus rsna wrap-up at 1024/1280/1900: open panel left (196/213/523) >= button right (179/194/504) and right <= viewport; position absolute z-index 30; opaque bg (#fff / rgb(22,27,34)) with 1px border; scrollHeight==clientHeight (17 and 33 entries, all links present); elementFromPoint on every in-viewport entry is inside the panel; doc scrollHeight and first p top unchanged; no horizontal overflow; after scrolling +1500 panel stays attached (button top 82-86, panel top 1px higher, same left), aria-expanded true; Escape closes and refocuses the button; outside click closes; link click closes and jumps (smooth scroll stalls in the hidden pane, verified with scroll-behavior auto). Note: rsna panel outer width 454px vs 28rem=448 (content-box padding), judged within "about 28rem". Not exercised: real Enter/Space key events (native button), entries near viewport top while masthead shown. Result: pass.

## Session 79 - F065 (coder)
post-ux.js TOC IIFE: breakpoint handler now also closes a stale open panel when the TOC moves (closeToc set after the toggle is built), is idempotent (only acts when mq.matches changes) and listens to both mq change and window resize (media change events stalled in the hidden browser pane). Narrow layout (sticky text-column TOC, overlay panel) already from F061/F062. Verified in iframes (resize event dispatched after width change): 1280 -> 764/1023 moves to .page__content, open panel closed, aria false, 1 nav.toc; 1276 back to sidebar; at 1023 content, toggle opens/closes with aria matching. All 4 verify cmds pass. Known: 1024 exact not measured (iframe scrollbar makes inner width 4px less); dark not re-measured.

## F065 Test report (tester, session 79)
init ok, rebuilt. Iframes (resize event after width change) on pi-bench (light) and rsna wrap-up (dark): sequence 1280->768->1280->375->1280 with the panel opened each time: always exactly 1 nav.toc; at <1024 it is in .page__content, at 1280 in .sidebar; aria-expanded matches panel visibility; at 768/375 wrapper position sticky, menu absolute with scrollHeight==clientHeight (no inner scroll), Escape and outside click close, scrollWidth==viewport, button sits above first paragraph; sticky top 77 after scroll 1500 (masthead shown). Open panel at 1280 then shrink to 1023: moved to content and closed (aria false); 1024 -> sidebar; 1023 toggle opens/closes correctly. Same nav/link nodes preserved across moves (scroll-spy listeners still bound). Not verified: scroll-spy highlight changes (rAF stalls in hidden pane; highlight stuck on first entry even at 1280, pre-existing/untestable here), real key events, hidden-masthead top at narrow (covered by F061).
Result: pass.

## Session 80 - F059 rework 2 (coder)
Chrome reset made unscoped (`nav.toc, .toc--js`, `aside.sidebar__right.sticky`; dark rule also border:0/radius 0). Open `.toc__menu`: max-height min(70vh,40rem), overflow-y auto; F064 side-by-side rule replaced by top:100%/left:0 below the button on desktop too. Added tests/toc_css_check.py (final-cascade check). Headless Chrome iframe at 1280 pi-bench light+dark: nav.toc and aside border 0, shadow none, bg transparent, radius 0; menu top 40px left 0 overflow-y auto max-height 630px, opaque bg, scrollWidth 1280. Not measured: 375/768/1900. Note: this reverses F062 no-inner-scroll and F064 right-side panel.

## F059 rework 2 Test report (tester, session 80)
init ok, tests/toc_css_check.py passes. Iframes (data-theme set, transitions off) on pi-bench at 375/768/1280/1900 x light/dark x collapsed/open: nav.toc, aside.sidebar__right and the ancestor up to .sidebar/.page__content all border 0, outline none, box-shadow none, bg rgba(0,0,0,0), radius 0, padding 0; header blue (#00688f light / #1a4f9c dark). Open menu: below nav (gap 4-6px), left == nav left, overflow-y auto, max-height 480/560px (70vh), scrollHeight 680 > clientHeight (internal scroll), opaque bg + 1px border in both themes, scrollWidth==viewport. Screenshots at 375 light and dark: only blue button visible, no grey box. Escape closes (aria false), button reopens. Not exercised: rsna URL guess was wrong (no TOC on that path), real key events. Result: pass.

## Session 81 - F062 (coder)
No code change: the F059 rework 2 commit already implements F062 (open .toc__menu absolute top:100% left:0, max-height min(70vh,40rem), overflow-y auto, opaque bg + border, Escape/outside/link close). Re-ran all 4 verify cmds (build, Escape grep, tests/toc_css_check.py, git diff on author-profile/_sidebar) - all pass. Claimed. Not re-measured in browser this session (tester covered 375/768/1280/1900 light/dark in session 80).

## F062 Test report (tester, session 81)
init ok, tests/toc_css_check.py passes. Iframes on pi-bench at 375/768/1280/1900 x light/dark: open menu absolute, top 4-6px below nav, left == nav left, overflow-y auto, max-height 70vh (480/490px at 700 high), scrollHeight>clientHeight, scrollTop settable, opaque bg (#fff / rgb(22,27,34)) + 1px border, z 20/30, page scrollHeight and first p top unchanged, no horizontal overflow, aria true on open; Escape closes + focus returns to button; outside click and entry click close. Sticky state (scroll 1500, 375/768/1280): panel bottom <= viewport. Note: at scroll 0 the button sits near/below the fold so the panel extends below the viewport (static 70vh, page scroll reveals it); judged acceptable. Not exercised: real Enter/Space key events (native button). Result: pass.

## Session 82 - F064 (coder)
No code change: the F059 rework 2 commit already replaced the right-opening rule (sidebar rule is now top:100%; left:0; z 30; max-width min(28rem,100vw-2rem); base max-height min(70vh,40rem), overflow-y auto, opaque bg+border). No `calc(100% +` rule remains. Re-ran all 4 verify cmds (build, toc_css_check, Escape grep, sidebar git diff): pass. Claimed. Not re-measured in browser this session (tester covered below-button panel in session 80).

## F064 rework Test report (tester, session 82)
init ok, tests/toc_css_check.py passes. Iframes (data-theme set, transitions off) on pi-bench at 1280/1900 x light/dark (1024 iframe is 1020 inner so layout stays narrow; not exact): panel left == nav left (16), top 6px below nav bottom, width 259/288 (<= 28rem), overflow-y auto, scrollHeight 680 > clientHeight 555 at 800px high, z 30, opaque bg (#fff / rgb(22,27,34)) + 1px border, 17 links, no horizontal overflow. After scroll 1500 panel stays under the sticky button, bottom 684-813 <= innerHeight, elementFromPoint at panel centre inside panel; Escape closes (aria false). Note: panel is wider than the 184px sidebar column (extends over text, max 28rem) - within spec wording. At scroll 0 the button is below the fold so panel starts off-screen (page scroll reveals). Not exercised: rsna, real key events, outside/link click re-check (covered in earlier sessions, logic unchanged). Result: pass.

## Session 83 - F065 (coder)
No code change: resize/breakpoint handling (session 79) and the below-button panel + tests/toc_css_check.py (session 80) already cover F065. Re-ran all 4 verify cmds (build, resize grep, toc_css_check, sidebar git diff): pass. Claimed. Not re-measured in browser this session.

## F065 rework Test report (tester, session 83)
init ok, tests/toc_css_check.py passes. Iframes (resize event after width change, transitions off) on pi-bench (375/768/1023/1024/1280 x light/dark, open and closed) and CNN-Architecture-Part-1 (375/768/1280/768/1024/1023 x light/dark): always 1 nav.toc; content at <=1023, sidebar at >=1024; aria matches open/closed; open menu 4-6px below nav, left == nav left, overflow-y auto, scrollHeight 680 > clientHeight 478-558, opaque bg + 1px border; nav and aside border 0, shadow none, bg transparent; no horizontal overflow; at 375 wrapper sticky, Escape and outside click close. Not exercised: real key events, scroll-spy highlight (hidden pane), hidden-masthead top. Result: pass.

## Session 84 - F066 (coder)
Added subscribe.buttondown_username (default "") to _config.yml; author-profile.html renders a form li first in .author__urls when set (single include serves desktop and mobile dropdown); styles at end of _post-ux.scss; test config .harness/tmp/subscribe-test.yml. Verified both verify cmds pass; blog/index.html and post footers have no form (other pages with author sidebar do, by design). Not visually checked in browser.

## F066 Test report (tester, session 84)
init ok; replay not configured (exit 4), EX070 executed by hand: test-config build of /blog/pi-bench-harness-iterations/ contains embed-subscribe/testuser (200 via static server), one form only (single include serves desktop+mobile), email input, form placed first in .author__urls before social icons; default build has 0 embed-subscribe; blog/index.html has none, no form in post footer; username stripped of whitespace. Browser pane was tiny (width 0-400), so visual layout only loosely checked (dropdown block, form first, icons follow). No RED record (red-skip noted by coder). Result: pass. Replay: build with --config _config.yml,.harness/tmp/subscribe-test.yml and grep.

## Session 85 - F067 (coder)
Follow button now has type=button, aria-expanded (false initially) and aria-controls=author-urls (id on ul.author__urls). _main.js: setFollowOpen() syncs class and aria-expanded, focuses the email input on open (when visible), Escape inside .author__urls-wrapper closes and refocuses the button. main.min.js rebuilt with `npm install --no-save uglify-js` + `npm run build:js` (node_modules is gitignored). Verified in headless Chrome iframes at 375 and 1280 with test config (form on): open -> aria true + focus in input; Escape -> aria false + focus on Follow; click toggle syncs. Known: at desktop the link list is always visible via CSS, so the toggle there only changes aria/class.

## F067 Test report (tester, session 85)
init ok; replay not configured/no examples (exit 2), steps executed by hand. Test-config build (subscribe testuser) served statically; iframes at 375 and 1280 on pi-bench: button type=button, aria-controls=author-urls resolves to ul#author-urls, aria-expanded false initially; click -> true, class open, focus in .subscribe-form__input; Escape keydown -> false, dropdown closed, focus on Follow; click toggles true/false; Escape while closed is a no-op. Gotcha: browser HTTP cache served stale main.min.js at first (false failure), resolved with fetch cache:'reload'. main.min.js committed and contains the new code. Not exercised: real Tab/Enter key events, form-off build in browser (code path: no input -> no focus move). Note desktop list is always visible via CSS, toggle only changes aria/class (known). No RED record (red-skip). Result: pass. Replay: build with --config _config.yml,.harness/tmp/subscribe-test.yml and repeat steps.

## Session 86 - F068 (coder)
Appended F068 block at end of _post-ux.scss: `.author__subscribe .subscribe-form__*` scoped rules (min-width 0 / max-width 100% so no overflow), :focus-visible ring (#1c55c4 light, #79b8ff dark), button hover, dark-mode button/placeholder colours. Existing F066 base styles already themed input/label in dark. No change to author-profile layout/spacing (F052-F054 untouched; Email still once). Both verify cmds pass. Not visually checked in a browser this session (CSS-only; ring/contrast chosen from existing tokens).

## F068 Test report (tester, session 86)
init ok; verify cmds pass. Test-config build served statically, iframes at 375/1280 x light/dark on pi-bench: no horizontal overflow, input/label/button contrast AA (btn 6.68 light, 4.75 dark; input 14.7). DEFECT: at 1280 the Subscribe button computes display:none (theme `.author__urls-wrapper button{display:none}` @min-width:64em). Focus ring not verifiable (iframe not focused, :focus-visible false); CSS rules present. Emails/gap F052-F054 not touched by the diff. Result: fail.

## Session 87 - F068 (retry)
- Fixed: theme rule `.author__urls-wrapper button{display:none}` (>=64em) hid Subscribe; added higher-specificity `display:inline-block` rule in _post-ux.scss. Verified by headless Chrome screenshot at 1280 (input + blue Subscribe visible, Follow/location gap intact, Email once). Verify commands re-run OK.

## F068 retry Test report (tester, session 87)
init ok; verify cmds pass. Fresh test-config build served statically, iframes at 375/1280 x light/dark (transitions off): Subscribe button now display block at 1280 (86px, inside list width) and 375; button/input/label colours follow theme (light #1c55c4/#fff, dark #2f6fdb/#161b22), no horizontal overflow, Email envelope once, subscribe li first. Focus ring not verifiable (hidden pane, :focus-visible false); CSS rule present. Gap F052-F054 untouched by diff. Result: pass.

## Session 88 - F069 (coder)
Added scripts/export_subscribers.py (stdlib): GET api.buttondown.com/v1/subscribers with Token auth, follows `next` pagination, CSV columns email,creation_date,type to stdout or --out; --dry-run prints endpoint + masked header; missing key -> stderr error, exit 1. RED recorded first (script missing), all 3 verify cmds pass. Live API not exercised (needs a real key; field names email_address/email fallback are from docs).

## F069 Test report (tester, session 88)
init ok; replay not configured (exit 4), EX071/EX072 executed by hand: no key -> stderr names BUTTONDOWN_API_KEY, exit 1 (whitespace-only key too); --dry-run with dummy -> prints GET https://api.buttondown.com/v1/subscribers and masked "Token du***", exit 0, no network. Probes via temp mock server (endpoint overridden in a temp wrapper): 2-page pagination followed, CSV header + rows, comma/quote escaping correct, --out FILE writes same CSV; invalid key against real API -> clean "HTTP 401" error, exit 1. Real-key export not exercised (human step); field names email_address/creation_date/type from docs. Stdlib only. Red record present. Result: pass. Replay: run the two commands in the examples.

## Session 89 - F070 (coder)
Added docs/subscribers.md (account, subscribe.buttondown_username, dashboard export, scripts/export_subscribers.py with BUTTONDOWN_API_KEY/--dry-run/--out, RSS-to-email with https://hllj.github.io/feed.xml, confirmed against _site/feed.xml self link). Verify cmd passes. Dashboard menu names are from memory of Buttondown UI; may drift.

## F070 Test report (tester, session 89)
Verify cmd passes. Read docs/subscribers.md and followed it: _config.yml has subscribe.buttondown_username (default ""), .harness/build.sh exists, scripts/export_subscribers.py flags (--dry-run, --out) and BUTTONDOWN_API_KEY behaviour (no key -> error exit 1; dummy key dry-run -> masked, exit 0) match the doc; feed URL https://hllj.github.io/feed.xml equals rel=self in _site/feed.xml. Not verifiable: Buttondown dashboard menu names (Settings -> API, Automations -> RSS) are external UI. No examples/replay. Result: pass.

## Session 90 - F071 (coder)
Added RSS li (fa-fw fa-rss, span.label RSS, href via relative_url to feed.xml) in _includes/author-profile.html between Email and Keybase; no CSS added. RED recorded first; all 3 verify cmds pass (one fa-rss and one fa-envelope in ul.author__urls on pi-bench; feed.xml has <feed). Home page has one author card RSS (footer has a separate pre-existing fa-rss-square Feed link). Not visually checked in a browser; same markup as Email row so existing li/a CSS applies.

## F071 Test report (tester, session 90)
init ok; replay not configured (exit 4); EX073 by hand: GET /feed.xml -> 200, body contains <feed. Verify cmds pass (fresh build): pi-bench ul.author__urls has one fa-rss link to feed.xml, one fa-envelope, label RSS; RSS li sits after Email, before Keybase. Home has 1 author ul (blog/index has no sidebar by design). Subscribe-test-config build: form present once, RSS and Envelope still 1 each, form above ul. Browser at 1024: RSS row 26px high, 16px icon, 90px wide, same flex/label colour as Twitter/Facebook/GitHub/Email; no overflow. RSS icon is theme brand orange like other brand icons. Not verified: real dark-theme toggle (emulated scheme did not change colours; label colour is token-driven), mobile dropdown at 375 (same shared markup). Red record present. Result: pass.
- Session 90 curator: refreshed .harness/learnings.md (dropped stale 51/57 status, added author card/subscribe/RSS notes and risks).

## Session 91 - F066 (coder)
Re-verification after P016 reworded F066; no product code change. Both verify cmds pass; EX070 checked by hand on a testuser build served statically (200, contains embed-subscribe/testuser). Config variants (empty/whitespace/null/missing -> no form, links stay) and self-probe recorded. No contract; not visually checked (layout is F072).
Hints: an override file with a bare `buttondown_username:` does not disable the form (config merge keeps the base value); use "". For F072/F073: /about/ currently returns 404 (no about page in _pages; only docs/_pages/about.md), but F072 verify and EX075 expect it, so that likely needs a human `ask`.

## F066 Test report (tester, session 91)
init ok. Replay: BASE_URL=http://127.0.0.1:4871 .harness/replay.sh F066 -> 1/1 PASS, base URL = `python3 -m http.server` over a fresh build with _config.yml,.harness/tmp/subscribe-test.yml (evidence .harness/evidence/F066/). Probes (separate builds): "" / "   " / key absent -> no embed-subscribe on any page, links stay; "  padded  " -> stripped; bare null override keeps base value (Jekyll merge, expected). testuser build: 26 pages with a form, each exactly one, inside ul#author-urls; blog/index.html 0. F068/F071 verify cmds pass. Coverage: not available (exit 4, no runner). No contract. Form not submitted (real Buttondown account).
Out of scope (F072 layout): headless 1280 screenshot in dark scheme shows the form on a light grey box with a faint label and a white Follow button with near-invisible text. Dark headless screenshots are unreliable here, so check by hand while doing F072.
Replay by hand: build with the test config into a temp dir, serve it, then BASE_URL=<url> .harness/replay.sh F066.
- Session 91 curator: refreshed .harness/learnings.md (live Buttondown username, P016/F072-F073 notes, /about/ gap, replay and JS build commands).

## Session 92 - F072 (coder): blocked on a human decision, no product code change
init ok. Confirmed /about/ is 404 and _site/about/ is absent after a fresh build, so F072 verify[2] and EX075 cannot pass; F073 verify reads _site/about/index.html too. Filed `ask` on F072 (A: create /about/, content to be given; B: amend F072/F073 to use /). Not claimed, no RED recorded, no self-probe.
Hints once answered: markup is _includes/author-profile.html (button, then ul#author-urls with li.author__subscribe first); bug rules are in _post-ux.scss (~line 537 li:first-child grid, ~line 809 .author__urls-wrapper .btn inline-flex, which also overrides the theme's desktop button hide; form styles ~line 1000); stickySideBar in assets/js/_main.js keys on button visibility.

## Session 93 - F074 (coder)
Moved the home intro unchanged into new _pages/about.md (/about/, single layout, author sidebar); index.html is now front matter only; added About as last menu item. Also fixed greedy-nav (assets/js/plugins/jquery.greedy-navigation.js, main.min.js rebuilt): it ignored the theme toggle width, so with six items "Home" was clipped under the subtitle at 768; it now also re-measures after web fonts load.
Verified: 5 verify cmds exit 0, replay 3/3 (dev and production build), body diff identical, iframe measurement 320-1280, menu click at 375, headless screenshots. No contract. Self-probe recorded.
Known (outside description): About shows the theme's "N min read" line under the title; dark headless screenshots show the author-card Follow/subscribe styling issue that belongs to F072; second photo is lazy-loaded like post images.
Hints: /about/ now exists, so F072's open `ask` (about missing /about/) is resolved by this feature.

## F074 Test report (tester, session 93): PASS
Ran: init ok; fresh build; `BASE_URL=http://127.0.0.1:4000 .harness/replay.sh F074` 3/3 (replay.base_url not configured in config.json); the verify cmds pass. About body identical to the previous index.html body (git show bc3521d7). Headless Chrome via CDP: /, /page2/, /page4/ post list only, 5 cards, pagination and View all; /about/ photos naturalWidth 1536/1080; 320/375/768/1280 light+dark no overflow/overlap/clipping; resize sweep 1280->320->1280 clean; real click on About (1280, and via hamburger at 375); no JS errors; screenshots viewed. Coverage unavailable (exit 4). No contract; no red-skip.
Regression: re-ran verify cmds of passing features; only F060 verify[3] exits 1 (git diff of author sidebar files since an old commit; F074 does not touch them).
Notes, not failures: at 375/768 About sits in the hamburger menu; About shows "2 min read" under the title; dark 1280 author card (pale subscribe box, faint Follow) is the F072 issue, also on other pages.
Replay by hand: BASE_URL=http://127.0.0.1:4000 .harness/replay.sh F074

## Session 94 - F072 (coder), 2026-12-05
Subscribe card redesign: note added to the form; location li has class author__location (replaces li:first-child grid rule); Follow button hidden >=1024; card border on li.author__subscribe; reset theme grey form bg (was the "light grey box" in dark); dark styles for card, dropdown, Follow button and near-black icons; fixed 16rem dropdown below 1024; _main.js never makes the author sidebar sticky (keeps previous TOC behaviour) and closes the dropdown when crossing to desktop; main.min.js rebuilt.
Verified: 4 verify cmds exit 0, replay 2/2, headless Chrome (CDP) at 320-1600 (sizes, overflow, focus/Escape, resize, TOC same as HEAD build, computed contrast light/dark, screenshots), username-blank build. No contract. Self-probe recorded. Form not submitted.
Known (outside description): with JS disabled the mobile Follow dropdown cannot open (theme behaviour).
Hints: F073 can reuse the form markup but ids (bd-email) must differ; theme _forms.scss gives every form a grey bg/padding, reset it. F063 verify[4] is a `git diff HEAD` check, fails only while uncommitted.

## F072 Test report (tester, session 94): PASS
Ran: init ok; build; `BASE_URL=http://127.0.0.1:4000 .harness/replay.sh F072` 2/2; 4 verify cmds exit 0. Headless Chrome via CDP on /, /about/, a post: 1024/1280/1600 no Follow button, bordered card, input = button width, 500-char email no overflow, location full row, gap >=12px, Email/RSS once; 320/375/768/1023 dropdown inside viewport, focus to input, Escape returns focus; resize across 1024 with dropdown open both ways clean; empty/spaces/abc/a@ blocked; valid submit intercepted before leaving the machine (POST to Buttondown, new tab, original page unchanged); light+dark contrast text >=5.4, focus rings >=3.0; TOC positions/active item match a ffc88908 baseline build; blank username build (27 pages) no form/card, links stay; no JS exceptions. F068/F071/F074 verify cmds and F074 replay checked.
Coverage unavailable (exit 4, no runner). No contract.
Not covered: real Buttondown response; browsers other than Chrome. Native validation rejects non-ASCII local parts (e.g. "Üser@..."), browser behaviour.
Replay by hand: BASE_URL=http://127.0.0.1:4000 .harness/replay.sh F072

## Session 95 - F073 (coder), 2026-12-05
Added _includes/post-subscribe.html (config-gated, input id post-bd-email), included in single.html after .page__content only for page.collection == "posts"; styles at end of _post-ux.scss, hidden in print.
Gotcha: .page__content floats left, so a clearing element swallows its own margin-top; an empty .subscribe-clear div precedes the box.
Verified: 6 verify cmds exit 0, replay 1/1 (F072 2/2; F066/F068/F071/F072 verify ok), headless Chrome (CDP) 320-1280 light/dark, labels, Follow focus, validation, intercepted submit (nothing sent), print, no-JS, all 20 posts. Self-probe recorded. No contract.
Known (pre-existing, outside description): at 375px CNN-Architecture-Part-2 and SVM-Introduction-Part-1..3 overflow horizontally with or without the box.

## F073 Test report (tester, session 95): PASS
Ran: init ok; build; `BASE_URL=http://127.0.0.1:4000 .harness/replay.sh F073` 1/1 (F072 2/2 regression); 6 verify cmds exit 0; RED record present.
Headless Chrome via CDP: 20/20 posts exactly one box, box width = text column at 375/768/1280 (also 320/1023/1024), order content < box < share < related, 360-char email no overflow; light/dark contrast text >=5.48, input border >=3.77, focus rings 2px (screenshots); empty/spaces/abc/a@ invalid, valid submit (preventDefault, nothing sent) posts email+embed to Buttondown, target popupwindow, Enter works; each label focuses own input; Follow at 320/375/1023 focuses bd-email, Escape returns to button; /, /blog/, /about/, categories, tags, 404 no box; print display none; "" and "   " username builds have no box/clear div; no JS exceptions.
Coverage unavailable (exit 4, no runner). No contract. Not covered: real Buttondown response, other browsers.
Out of scope (pre-existing, same width with box hidden): at 375px CNN-Architecture-Part-2 and SVM-Introduction-Part-1..3 overflow horizontally (388-512px). Dark-mode prev/next dates look faint (not part of this box).
Replay by hand: BASE_URL=http://127.0.0.1:4000 .harness/replay.sh F073

## Session 96 - F075 (coder), 2026-12-05
One subscribe band: _includes/site-subscribe.html, included in default.html before #footer (input id site-bd-email, styles at end of _post-ux.scss). Removed the author-card form, post-subscribe include and their CSS; dropped the Follow input-focus code in _main.js (main.min.js rebuilt); updated _config.yml comment and docs/subscribers.md.
Interpretation: "page content area" = #main content box (max 1280, 1em padding), spanning sidebar column + content.
Verified: RED first; 4 verify cmds exit 0; replay F075 3/3, F074 3/3, F066 1/1 against a testuser build (F066 fails on the default server by design); F066/F071/F074 verify ok. Headless Chrome CDP 320-1600 on 11 pages (alignment, one block, row/stack, 44px controls, no autofocus), light/dark contrast, Tab focus rings, label click, validation, intercepted submit (nothing sent), Follow dropdown + Escape, print, no-JS, TOC same as HEAD build apart from the starting offset (sidebar is shorter). Self-probe recorded. No contract.
Known: search overlay shows the band under search results (it is on every page with the footer). F066 still todo (reworded by P018); needs its own claim.

## F075 Test report (tester, session 96): PASS
Ran: init ok; build; `BASE_URL=http://127.0.0.1:4000 .harness/replay.sh F075` 3/3; 4 verify cmds exit 0; RED record present. No contract. Coverage unavailable (exit 4, no runner).
Headless Chrome (CDP, temp HOME): 32 built pages x 320/375/768/1023/1024/1280/1600 (dark on 6 pages): one block, edges = #main content box, next sibling #footer, nothing overlaps, 44px controls, row >=600 / stacked below, no focus/scroll on load. 360-char email no overflow; label click focuses input; empty/blank/abc/a@/"a b@x.com" blocked; valid click and Enter submit (preventDefault, nothing sent) post email+embed to Buttondown, target popupwindow; light text >=6.4, border 4.07; dark text >=5.48, border 3.56; 2px focus rings; no sidebar form; Follow below 1024 opens links only, aria-expanded synced, Escape returns focus; no Follow >=1024; print hidden; no-JS renders; username "   " build: no block anywhere, sidebar links stay; TOC at 1280 behaves as in a 432bbd73 build; no JS exceptions.
Superseded (not filed as regression, P018 asks for it): F073 example EX076 and verify cmds [1]-[3], and F072 verify [1], now fail because they require the old post box / author-card form. F072 examples 2/2 and F071/F074 pass. A human should retire or amend F073 (and F072's stale verify).
Out of scope (pre-existing): CNN-Architecture-Part-2 and SVM-Introduction-Part-1..3 overflow horizontally at 320/375 (388-512px). The band also shows under the search overlay, as the footer does.
Not covered: real Buttondown response, other browsers.
Replay by hand: BASE_URL=http://127.0.0.1:4000 .harness/replay.sh F075

## Session 97 - F066 (coder), 2026-12-05
Re-verification only (P018 rewording): no product code change. red --skip; 2 verify cmds exit 0; replay 1/1 against a testuser build; self-probe recorded (username variants, read-only dest, stale output). No contract. Nothing submitted to Buttondown. Replay on the default dev server fails by design (real username).
