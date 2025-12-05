import { useAuthStore } from "../stores/auth";

export default {
  mounted(el, binding) {
    const authStore = useAuthStore();
    const { value } = binding; // 获取指令的值，例如 'sys:user:delete'
    const permissions = authStore.permissions; // 获取当前用户拥有的所有权限

    if (value && value instanceof Array && value.length > 0) {
      // 如果传的是数组 v-permission="['sys:user:add','sys:user:edit']"
      const hasPermission = permissions.some((perm) => {
        return value.includes(perm);
      });

      if (!hasPermission) {
        el.parentNode && el.parentNode.removeChild(el);
      }
    } else {
      // 如果传的是字符串 v-permission="'sys:user:delete'"
      if (!permissions.includes(value)) {
        // 如果没有权限，直接把这个元素从 DOM 树里移除
        el.parentNode && el.parentNode.removeChild(el);
      }
    }
  },
};
