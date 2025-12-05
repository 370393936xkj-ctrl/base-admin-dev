import router from "./router";
import { useAuthStore } from "./stores/auth";

const whiteList = ["/login"];

router.beforeEach(async (to, from, next) => {
  const hasToken = localStorage.getItem("token");
  const authStore = useAuthStore();

  if (hasToken) {
    if (to.path === "/login") {
      next({ path: "/" });
    } else {
      // 【关键修改】这里改成判断 isPermissionLoaded
      // 原来是: if (authStore.menus.length === 0)
      if (!authStore.isPermissionLoaded) {
        try {
          await authStore.fetchPermissions();
          // 拉取完了，哪怕菜单是空的，isPermissionLoaded 也变成 true 了
          // 下次循环就不会进来了，打破死循环！
          next({ ...to, replace: true });
        } catch (error) {
          authStore.logout();
          next("/login");
        }
      } else {
        next();
      }
    }
  } else {
    if (whiteList.includes(to.path)) {
      next();
    } else {
      next("/login");
    }
  }
});
