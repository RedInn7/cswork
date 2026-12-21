# CSWork 山大 OJ 版

独立入口为 /sduoj。使用 CSWork 同源登录、题面、评测和记录接口，原站不加载此版本的组件。首页、题库、SQL 专项、提交记录和个人账号分别使用 #/home、#/problem、#/sql、#/submission 和 #/account。Google 登录后返回当前页面。题库快照来自 CSWork 的 500 题专题和公开样例，难度按力扣题号匹配。完整题面和评测由主站鉴权。

在仓库根目录执行 `npm run build:sduoj` 后即可用原站开发服务器访问。修改本目录后重新执行 `npm run build --prefix tools/sduoj`。构建产物位于 public/sduoj-assets，生产构建自动生成。

基于 [SDUOJ/sduoj-web](https://github.com/SDUOJ/sduoj-web/tree/ccb2a49fa22c9be4346b0a4d36e4b2e6ffe93727) 的 Vue 2 用户前端，沿用其导航、题库、题号、题面、提交记录和组件样式。2026-12-21 修改为 CSWork 数据与账号接口，增加移动端筛选和编辑器。该独立前端的改编代码按 [GPL-3.0](./LICENSE) 提供。题目资料和第三方组件保留各自权利。此版本由 CSWork 维护。
