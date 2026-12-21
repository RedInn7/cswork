# CSWork 山大 OJ 版

入口为 `/sduoj`。Vue 题库和原版各自提供导航。经典版通过 `/sduoj/work` 使用共享的做题、评测、复习、面试和账号功能，无需挂载原版侧栏。原版入口暂时保留。

## 数据与编辑器

- 以当前账号的公开题库和 OA 目录为准，按题号合并，保留原题号、权限和评测状态。只读 OA 题单独展示，不伪造评测结果。经典题单映射只显示已接入的题目。
- 每日一题、全量通过情况、最近 100 次正式提交来自共享服务。提交和云草稿沿用原有账号。题库筛选和分页随返回链接保存。
- 做题页直接使用共享 Monaco 编辑器。新用户默认上下布局，已保存设置优先。旧山大版草稿按账号、题号、模式和语言读取，不覆盖现有草稿。
- 更多菜单进入专题训练、模拟 OA、评测状态、进度、复习、面试题与面经等工作区。课程和教师功能沿用原权限。

## 构建与验证

在仓库根目录执行 `npm run build:sduoj`，随后使用项目开发服务器访问。修改本目录后执行 `npm run build --prefix tools/sduoj`。构建产物位于 public/sduoj-assets，生产构建自动生成。目录及进度测试执行 `node --test tools/sduoj/catalog.test.mjs tests/sduoj-history.test.mjs`，编辑器兼容测试执行 `node --import tsx --test tests/sduoj-editor.test.ts`。

## 许可

经典题库基于 [SDUOJ/sduoj-web](https://github.com/SDUOJ/sduoj-web/tree/ccb2a49fa22c9be4346b0a4d36e4b2e6ffe93727) 的 Vue 2 用户前端。2026-12-21 修改为 CSWork 数据与账号接口，后续加入全量目录、移动端筛选和独立工作区导航。改编代码按 [GPL-3.0](./LICENSE) 提供。题目资料和第三方组件保留各自权利。此版本由 CSWork 维护。
