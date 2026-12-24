// StrictDoc이 만든 추적성 화면을 대시보드 안의 프레임에 보여준다.
// 같은 사이트에 배포된 페이지이므로, 메뉴처럼 대시보드와 겹치는 부분은 숨기고 고른 모듈만 남긴다.

export const VIEWS = {
  matrix: { name: "추적성 매트릭스", url: () => "traceability_matrix.html" },
  trace: { name: "요구사항별 연결", url: m => m.page.replace(/\.html$/, "-TRACE.html"), single: true },
  source: { name: "소스 커버리지", url: () => "source_coverage.html" },
};

const CSS = `
:root{color-scheme:inherit;--base-rhythm:6px;--base-gap:14px;--base-font-size:15px}
:root[data-dark]{color-scheme:dark;--color-bg-main:#1c1c1e;--color-bg-contrast:#1c1c1e;--color-bg-secondary:rgb(255 255 255/5%);--color-bg-secondary-invert:rgb(255 255 255/12%);
  --color-fg-main:#f5f5f7;--color-fg-contrast:#fff;--color-fg-secondary:#a1a1a6;--color-border:rgb(255 255 255/16%);--color-placeholder:rgb(255 255 255/30%);--color-highlight:#4a4210;--color-highlight-secondary:#2c2c2e;--color-red:#ff6b5a;--color-green:#30d158;
  --requirement-border-color:#48484a;--requirement-bg-dark-color:#2c2c2e;--requirement-bg-light-color:#1c1c1e;--requirement-label-color:#a1a1a6}
:root[data-dark] :is(sdoc-node,sdoc-node-content,sdoc-node-content *){background-color:transparent!important}
:root[data-dark] .highlight :is(.c,.c1,.cm,.cp,.cpf){color:#8fc7c7}:root[data-dark] .highlight :is(.k,.kt,.kr){color:#7ee08a}:root[data-dark] .highlight .nf{color:#8ab8ff}:root[data-dark] .highlight :is(.m,.mi,.s){color:#ffb38a}
:root:not([data-dark]){--color-bg-main:#fff;--color-fg-secondary:#6e6e73}
.layout_nav,.layout_tree,.layout_toc,.layout_header,.layout_footer,.anchor_block{display:none!important}
.layout{display:block!important;height:100vh}
.layout_main,.main{height:100%!important}
.main{padding:var(--base-gap)!important;overflow:auto!important;overscroll-behavior:auto}
.traceability_matrix,.project_coverage{width:100%!important;margin:0!important}
.traceability_matrix__thead th{white-space:normal}
.traceability_matrix__file a{color:var(--color-fg-main);text-decoration:underline;text-underline-offset:2px}
[data-off]{display:none!important}
@media(max-width:1000px){
  [data-viewtype=traceability] .content{display:block;width:100%;max-width:720px;min-width:0;margin:0 auto}
  [data-viewtype=traceability] .content_item{margin-bottom:14px}
  [data-viewtype=traceability] .content_item:not(:has(*)),[data-viewtype=traceability] .content_item::before{display:none}
  [data-viewtype=traceability] .content_item[data-role=children]{padding-left:20px}
  .requirement-tree_node{max-width:none;flex:1}
}
@media(max-width:640px){
  :root{--base-gap:8px;--base-font-size:14px}
  .main{scrollbar-gutter:auto}
  .traceability_matrix,.traceability_matrix tbody,.traceability_matrix tr,.traceability_matrix td{display:block}
  .traceability_matrix__thead,.traceability_matrix td:not(:has(*)){display:none!important}
  .traceability_matrix td{border:0}
  .traceability_matrix tr{border:solid var(--color-border);border-width:0 1px 1px}
  .traceability_matrix__anchor{border-top-width:1px!important}
  .traceability_matrix td.traceability_matrix__document{position:static}
  .traceability_matrix__file{overflow-wrap:anywhere}
  .source-file__source{left:0!important;padding-top:0!important}
  .source-file__source .sdoc-table_key_value{display:none}
  .source{width:100%!important;font-size:12px!important}.source pre{white-space:pre-wrap;overflow-wrap:anywhere}
  .project_coverage thead th{font-size:11px;white-space:normal;width:76px;overflow-wrap:anywhere}
  .project_coverage tr:first-child th:first-child{width:auto}
  .project_coverage-folder td{padding-left:0!important}
  .project_coverage :is([data-id=lines_total],[data-id=lines_all],[data-id=lines_covered],[data-id=func_total],[data-id=func_covered]),.project_coverage thead tr:last-child th:not(:has([data-id$=percent])){display:none}
}`;

/** 고른 모듈에 해당하는 행만 남긴다. on(모듈)은 그 모듈을 보일지 돌려준다 */
function filter(doc, on, moduleOf) {
  const hide = (e, off) => e.toggleAttribute("data-off", off);
  // 매트릭스: 문서 제목 행부터 다음 제목 행 앞까지가 한 모듈이다
  let block = [];
  const flush = () => {
    const uid = block.map(tr => tr.querySelector("[data-uid]")?.dataset.uid).find(Boolean);
    if (uid) for (const tr of block) hide(tr, !on(moduleOf.get(uid)));
    block = [];
  };
  for (const tr of doc.querySelectorAll(".traceability_matrix tbody tr")) {
    if (tr.classList.contains("traceability_matrix__anchor")) flush();
    block.push(tr);
  }
  flush();
  // 소스 커버리지: 보이는 파일이 있는 폴더만 남긴다. 뒤에서부터 보면 파일이 폴더보다 먼저 나온다
  const need = new Set(), depth = tr => parseInt(tr.cells[0].style.paddingLeft) || 0;
  for (const tr of [...doc.querySelectorAll(".project_coverage tbody tr")].reverse()) {
    if (tr.classList.contains("project_coverage-folder")) {
      const d = depth(tr);
      hide(tr, !need.has(d));
      if (need.delete(d) && d) need.add(d - 10);
    } else {
      const path = tr.querySelector("[title]")?.title || "";
      const off = !on("//" + path.split(/\/(?:src|test)\//)[0]);
      hide(tr, off);
      if (!off) need.add(parseInt(tr.querySelector(".project_coverage-file-indent")?.style.paddingLeft) || 0);
    }
  }
}

/** frame: iframe, onState({ home, error, url }): 프레임이 다른 페이지로 옮겨 가거나 열리지 않았을 때 */
export function sdocViewer(frame, onState) {
  let now = null;    // { url, on, moduleOf }
  const dark = () => { const t = document.documentElement; return t.dataset.theme ? t.dataset.theme === "dark" : matchMedia("(prefers-color-scheme:dark)").matches; };
  const paint = () => frame.contentDocument?.documentElement.toggleAttribute("data-dark", dark());
  const same = url => new URL(url, location.href).pathname === frame.contentWindow.location.pathname;
  const apply = () => filter(frame.contentDocument, now.on, now.moduleOf);
  // 좁은 화면에서는 소스 커버리지의 비율 열만 남기므로 묶음 제목의 칸 수도 줄인다
  const fit = narrow => {
    for (const th of frame.contentDocument.querySelectorAll(".project_coverage thead th[colspan]")) {
      th.dataset.span ??= th.colSpan;
      th.colSpan = narrow ? 1 : th.dataset.span;
    }
  };

  frame.addEventListener("load", () => {
    const doc = frame.contentDocument;
    if (!now || !doc || frame.contentWindow.location.href === "about:blank") return;
    const ok = !!doc.querySelector(".layout_main");
    if (ok) {
      doc.head.append(Object.assign(doc.createElement("style"), { textContent: CSS }));
      paint();
      apply();
      const mq = frame.contentWindow.matchMedia("(max-width:640px)");
      fit(mq.matches);
      mq.addEventListener("change", e => fit(e.matches));
      // 다음 페이지가 정리되기 전에 잠깐 보이지 않게 한다
      frame.contentWindow.addEventListener("pagehide", () => { frame.style.visibility = "hidden"; });
    }
    frame.style.visibility = ok ? "" : "hidden";
    onState({ error: !ok, home: same(now.url), url: frame.contentWindow.location.href });
  });
  matchMedia("(prefers-color-scheme:dark)").addEventListener("change", paint);

  return {
    /** 같은 페이지면 다시 읽지 않고 모듈만 다시 거른다 */
    show(next, force) {
      const reload = force || now?.url !== next.url;
      now = next;
      if (reload) {
        frame.style.visibility = "hidden";
        frame.contentWindow.location.replace(new URL(next.url, location.href).href);   // 뒤로 가기 기록에 남기지 않는다
      } else if (frame.contentDocument?.querySelector(".layout_main")) apply();
    },
  };
}
