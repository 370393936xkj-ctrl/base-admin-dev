import { defineStore } from "pinia";
import { ref } from "vue";
import { login as loginApi } from "../api/auth";
import { getMyPermissions } from "../api/user";
import { useTagsStore } from "./tags"; // 1. 引入 Tags Store

// 定义一个名为 'auth' 的 Store
export const useAuthStore = defineStore("auth", () => {
  // 1. State
  const token = ref(localStorage.getItem("token") || "");
  const menus = ref([]);
  const permissions = ref([]);
  // 定义标记
  const isPermissionLoaded = ref(false);

  // 2. Actions
  const login = async (username, password) => {
    try {
      const res = await loginApi(username, password);
      token.value = res.access_token;
      localStorage.setItem("token", res.access_token);
      return true;
    } catch (error) {
      return Promise.reject(error);
    }
  };

  const fetchPermissions = async () => {
    const res = await getMyPermissions();
    menus.value = res.menus;
    permissions.value = res.permissions;
    // 标记为已加载
    isPermissionLoaded.value = true;
    return res;
  };

  const logout = () => {
    token.value = "";
    menus.value = [];
    permissions.value = [];
    isPermissionLoaded.value = false;
    localStorage.removeItem("token");
    // 2. 调用 Tags 重置
    const tagsStore = useTagsStore();
    tagsStore.resetTags();
  };

  // 3. 【关键修改】这里必须把 isPermissionLoaded 导出去，外部才能读到！
  return {
    token,
    menus,
    permissions,
    isPermissionLoaded, // <--- 加上这个就好了
    login,
    logout,
    fetchPermissions,
  };
});
