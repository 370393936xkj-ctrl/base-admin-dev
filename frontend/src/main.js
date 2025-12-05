import { createApp } from "vue";
import App from "./App.vue";
import { createPinia } from "pinia";
import ElementPlus from "element-plus";
import "element-plus/dist/index.css";
import "./style.css";

// 1. 【新增】引入权限控制 (要在 mount 之前)
import "./permission";

// 1. 【新增】引入所有图标
import * as ElementPlusIconsVue from "@element-plus/icons-vue";

// 1. 引入路由配置
import router from "./router";
import permission from "./directives/permission"; // 1. 【新增】导入指令
const app = createApp(App);

app.use(ElementPlus);
// 2. 使用路由
app.use(router);
app.use(createPinia());
// 2. 【新增】注册全局指令
app.directive("permission", permission);

// 2. 【新增】遍历并全局注册所有图标
// 这样 <component :is="menu.icon" /> 里的字符串就能自动找到对应的图标组件了
for (const [key, component] of Object.entries(ElementPlusIconsVue)) {
  app.component(key, component);
}
app.mount("#app");
