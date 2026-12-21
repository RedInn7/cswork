// Independent document: the Vue front end does not mount inside the main React app.
export function GET() {
  return new Response(
    `<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,follow">
<title>CSWork · SDUOJ 题库</title>
<link rel="stylesheet" href="/sduoj-assets/style.css">
<script type="module" src="/sduoj-assets/app.js"></script>
</head>
<body><div id="app"><noscript>请开启 JavaScript 或<a href="/">返回主站</a>。</noscript></div></body>
</html>`,
    {
      headers: {
        'Content-Type': 'text/html; charset=utf-8',
        'Cache-Control': 'no-cache',
      },
    },
  );
}
