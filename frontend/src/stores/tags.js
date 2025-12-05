import { defineStore } from "pinia";
import { ref, watch } from "vue";
import { useRoute, useRouter } from "vue-router";

export const useTagsStore = defineStore("tags", () => {
  const route = useRoute();
  const router = useRouter();

  // 首页的标准定义
  const HOME_TAG = { title: "控制台", path: "/", fullPath: "/" };

  // 1. 初始化逻辑优化：优先读取缓存，但强制清洗重复的首页
  const initTags = () => {
    const stored = localStorage.getItem("base-admin-tags");
    if (stored) {
      let parsed = JSON.parse(stored);
      // 过滤掉所有 path 为 / 的旧数据，重新把标准 HOME_TAG 放第一位
      parsed = parsed.filter((t) => t.path !== "/");
      return [HOME_TAG, ...parsed];
    }
    return [HOME_TAG];
  };

  const tags = ref(initTags());

  // 持久化
  watch(
    tags,
    (newTags) => {
      localStorage.setItem("base-admin-tags", JSON.stringify(newTags));
    },
    { deep: true }
  );

  // 添加标签 (核心去重修复)
  const addTag = (view) => {
    // 1. 排除登录页
    if (view.path.includes("/login")) return;

    // 2. 首页判重：只要是根路径，或者 meta.title 是控制台，就视为首页
    const isHome = view.path === "/" || view.name === "Dashboard";

    if (isHome) {
      // 检查当前列表里是否真的有首页，没有才加（理论上初始化就有）
      const hasHome = tags.value.some((t) => t.path === "/");
      if (!hasHome) {
        tags.value.unshift(HOME_TAG);
      }
      return; // ⛔️ 首页绝对不重复添加
    }

    // 3. 普通页面判重
    const isExist = tags.value.some((tag) => tag.path === view.path);
    if (!isExist) {
      tags.value.push({
        title: view.meta.title || "Unknown",
        path: view.path,
        fullPath: view.fullPath,
      });
    }
  };

  // 删除标签
  const removeTag = (path) => {
    if (path === "/") return; // 保护首页

    const index = tags.value.findIndex((tag) => tag.path === path);
    if (index >= 0) {
      tags.value.splice(index, 1);
      // 如果删除的是当前激活的，跳到最后一个
      if (path === route.path) {
        const lastTag = tags.value[tags.value.length - 1];
        router.push(lastTag ? lastTag.fullPath : "/");
      }
    }
  };

  const closeOthers = () => {
    const currentPath = route.path;
    if (currentPath === "/") {
      tags.value = [HOME_TAG];
    } else {
      // 保留首页 + 当前页
      const currentTag = tags.value.find((t) => t.path === currentPath);
      tags.value = currentTag ? [HOME_TAG, currentTag] : [HOME_TAG];
    }
  };

  const closeAll = () => {
    tags.value = [HOME_TAG];
    router.push("/");
  };

  // ✨ 新增：重置 Tag 状态 (用于退出登录)
  const resetTags = () => {
    tags.value = [HOME_TAG];
    localStorage.removeItem("base-admin-tags"); // 彻底清除缓存
  };

  return { tags, addTag, removeTag, closeOthers, closeAll, resetTags };
});
