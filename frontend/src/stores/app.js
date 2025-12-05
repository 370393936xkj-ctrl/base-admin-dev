import { defineStore } from "pinia";
import { ref } from "vue";
import { useDark, useToggle } from "@vueuse/core";

export const useAppStore = defineStore("app", () => {
  // 1. 侧边栏折叠状态
  const isCollapse = ref(false);
  const toggleCollapse = () => {
    isCollapse.value = !isCollapse.value;
  };

  // 2. 黑暗模式管理 (自动绑定 html class="dark")
  const isDark = useDark({
    storageKey: "base-admin-theme", // 记住用户偏好
  });
  const toggleDark = useToggle(isDark);

  return {
    isCollapse,
    toggleCollapse,
    isDark,
    toggleDark,
  };
});
