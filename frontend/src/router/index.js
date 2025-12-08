import { createRouter, createWebHistory } from "vue-router";

// 引入组件
import Login from "../views/Login.vue";
import BasicLayout from "../layouts/BasicLayout.vue";
import Home from "../views/Home.vue";
import UserIndex from "../views/user/Index.vue";
import RoleIndex from "../views/role/Index.vue";
import MenuIndex from "../views/menu/Index.vue";
import LogIndex from "../views/log/Index.vue";
import AiIndex from "../views/ai/Index.vue";
import SysConfig from "../views/system/config/index.vue";
import MetaData from "../views/metadata/Index.vue";
const routes = [
  {
    path: "/login",
    name: "Login",
    component: Login,
  },
  {
    path: "/",
    component: BasicLayout,
    redirect: "/dashboard",
    children: [
      {
        path: "dashboard",
        name: "Dashboard",
        component: Home,
        meta: { title: "控制台" },
      },
      // 2. 【新增】用户管理路由
      {
        path: "users", // 访问路径是 /users
        name: "UserList",
        component: UserIndex,
        meta: { title: "用户管理" },
      },
      // 【新增】角色管理
      {
        path: "roles",
        name: "RoleList",
        component: RoleIndex,
        meta: { title: "角色管理" },
      },
      {
        path: "menus",
        name: "MenuList",
        component: MenuIndex,
        meta: { title: "菜单管理" },
      },
      {
        path: "logs",
        name: "LogList",
        component: LogIndex,
        meta: { title: "操作日志" },
      },
      {
        path: "ai-chat",
        name: "AiChat",
        component: AiIndex,
        meta: { title: "AI 数据助手", icon: "el-icon-chat-dot-round" },
      },
      {
        path: "config",
        name: "SysConfig",
        component: SysConfig,
        meta: { title: "参数配置", icon: "Setting" },
      },
      {
        path: "/metadata",
        name: "MetadataEditor",
        component: MetaData,
        meta: { title: "数据字典", icon: "Memo" },
      },
    ],
  },
];

const router = createRouter({
  history: createWebHistory(),
  routes,
});

export default router;
