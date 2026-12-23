// quality/와 traceability/의 Markdown에서 머리말과 표를 읽는다.

const cells = line => line.trim().replace(/^\||\|$/g, "").split(/(?<!\\)\|/).map(c => c.trim().replaceAll("\\|", "|"));

/** 맨 위 --- 사이의 "이름: 값"을 읽는다. */
export const frontMatter = text => Object.fromEntries((text.match(/^---\r?\n([\s\S]*?)\r?\n---/)?.[1] ?? "").split(/\r?\n/)
  .map(l => l.match(/^(\w+):\s*(.*?)\s*$/)).filter(Boolean).map(m => [m[1], m[2]]));

/** 제목마다 첫 번째 표를 { 제목: [{ 열 이름: 값 }] }으로 읽는다. */
export function tables(text) {
  const out = {};
  let title = "", head = null;
  for (const line of text.split(/\r?\n/)) {
    const h = line.match(/^#+\s+(.+?)\s*$/);
    if (h) [title, head] = [h[1], null];
    else if (!line.trim().startsWith("|")) head = null;
    else if (!head) {
      if (!out[title]) out[title] = [], head = cells(line);
    } else if (!/^[\s|:-]+$/.test(line)) {
      const c = cells(line);
      out[title].push(Object.fromEntries(head.map((k, i) => [k, c[i] ?? ""])));
    }
  }
  return out;
}
