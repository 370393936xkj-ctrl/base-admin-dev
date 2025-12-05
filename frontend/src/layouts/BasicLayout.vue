<template>
  <div
    class="flex h-screen w-full bg-[#f4f7fe] dark:bg-[#09090b] overflow-hidden transition-colors duration-300"
  >
    <aside
      class="h-full flex flex-col z-30 shrink-0 relative shadow-xl bg-white dark:bg-[#09090b] text-gray-700 dark:text-white sidebar-container"
      :class="appStore.isCollapse ? 'sidebar-collapsed' : 'sidebar-expanded'"
    >
      <div
        class="h-16 flex items-center border-b border-gray-100 dark:border-white/5 overflow-hidden whitespace-nowrap transition-all duration-300"
        :class="
          appStore.isCollapse ? 'justify-center px-0' : 'justify-start pl-6'
        "
      >
        <div
          class="flex items-center w-full"
          :class="appStore.isCollapse ? 'justify-center' : 'gap-3'"
        >
          <div
            class="w-8 h-8 rounded-lg flex items-center justify-center shrink-0 shadow-lg text-white transition-all duration-300"
            style="
              background: linear-gradient(135deg, #10b981 0%, #059669 100%);
              box-shadow: 0 4px 6px -1px rgba(16, 185, 129, 0.3);
            "
          >
            <svg
              width="18"
              height="18"
              viewBox="0 0 24 24"
              fill="none"
              stroke="currentColor"
              stroke-width="2.5"
              stroke-linecap="round"
              stroke-linejoin="round"
            >
              <path
                d="M12 2L2 7l10 5 10-5-10-5zM2 17l10 5 10-5M2 12l10 5 10-5"
              />
            </svg>
          </div>
          <span
            class="font-bold text-lg tracking-wide sidebar-title"
            :class="
              appStore.isCollapse
                ? 'sidebar-title-hidden'
                : 'sidebar-title-visible'
            "
          >
            Base<span style="color: #10b981">Admin</span>
          </span>
        </div>
      </div>

      <el-scrollbar class="flex-1 py-4 custom-sidebar-scroll">
        <el-menu
          :default-active="route.path"
          :collapse="appStore.isCollapse"
          class="!border-none !bg-transparent w-full"
          :collapse-transition="false"
          unique-opened
          router
        >
          <el-menu-item
            v-for="menu in authStore.menus"
            :key="menu.path"
            :index="menu.path"
            class="mb-1 !rounded-xl group sidebar-item"
            :class="appStore.isCollapse ? 'mx-0' : 'mx-3'"
          >
            <el-icon
              :size="18"
              class="transition-transform duration-200 group-hover:scale-110"
            >
              <component :is="menu.icon" />
            </el-icon>
            <template #title>
              <span class="font-medium ml-3">{{ menu.name }}</span>
            </template>
          </el-menu-item>
        </el-menu>
      </el-scrollbar>

      <div
        class="p-4 border-t border-gray-100 dark:border-white/5 overflow-hidden whitespace-nowrap"
      >
        <div
          class="flex items-center p-2 rounded-xl hover:bg-gray-50 dark:hover:bg-white/5 cursor-pointer transition-colors"
          :class="
            appStore.isCollapse ? 'justify-center' : 'gap-3 justify-start'
          "
        >
          <div
            class="w-9 h-9 rounded-full p-[2px] shrink-0"
            style="background: linear-gradient(to top right, #10b981, #a7f3d0)"
          >
            <img
              src="https://cube.elemecdn.com/0/88/03b0d39583f48206768a7534e55bcpng.png"
              class="w-full h-full rounded-full object-cover border-2 border-white dark:border-[#111827]"
            />
          </div>
          <div
            class="flex flex-col sidebar-user-info"
            :class="
              appStore.isCollapse
                ? 'sidebar-user-info-hidden'
                : 'sidebar-user-info-visible'
            "
          >
            <span
              class="text-xs font-bold text-gray-700 dark:text-white/90 truncate"
              >Administrator</span
            >
            <span class="text-[10px] text-gray-400 dark:text-white/40 truncate"
              >Online</span
            >
          </div>
        </div>
      </div>
    </aside>

    <div
      class="flex flex-col flex-1 min-w-0 transition-all duration-300 h-full relative"
    >
      <header
        class="h-16 bg-white/80 dark:bg-[#09090b]/80 backdrop-blur-xl flex items-center justify-between px-6 z-20 shrink-0 border-b border-gray-200 dark:border-zinc-800"
      >
        <div class="flex items-center gap-4">
          <button
            @click="appStore.toggleCollapse"
            class="group h-8 w-8 flex items-center justify-center rounded-lg text-gray-500 hover:text-[#10b981] hover:bg-[#10b981]/10 transition-all duration-300 -ml-2"
          >
            <svg
              class="w-5 h-5 transition-transform duration-300"
              :class="appStore.isCollapse ? 'rotate-180' : ''"
              viewBox="0 0 24 24"
              fill="none"
              stroke="currentColor"
              stroke-width="2"
              stroke-linecap="round"
              stroke-linejoin="round"
            >
              <rect x="3" y="3" width="18" height="18" rx="2" ry="2"></rect>
              <line x1="9" y1="3" x2="9" y2="21"></line>
            </svg>
          </button>

          <el-breadcrumb separator="/" class="hidden md:flex select-none">
            <el-breadcrumb-item>Home</el-breadcrumb-item>
            <el-breadcrumb-item>{{
              route.meta.title || "Dashboard"
            }}</el-breadcrumb-item>
          </el-breadcrumb>
        </div>

        <div class="flex items-center gap-4">
          <button
            @click="appStore.toggleDark()"
            class="w-8 h-8 rounded-full flex items-center justify-center text-gray-500 dark:text-gray-400 hover:text-[#10b981] hover:bg-[#10b981]/10 transition-all"
          >
            <el-icon :size="18" class="transition-transform hover:rotate-12">
              <Moon v-if="appStore.isDark" />
              <Sunny v-else />
            </el-icon>
          </button>
          <div class="h-4 w-[1px] bg-gray-300 dark:bg-zinc-700"></div>
          <div
            class="flex items-center gap-2 cursor-pointer group"
            @click="handleLogout"
          >
            <span
              class="text-xs font-medium text-gray-500 dark:text-gray-400 group-hover:text-gray-900 dark:group-hover:text-white transition-colors"
              >Log out</span
            >
            <el-icon
              class="text-gray-400 group-hover:text-red-500 transition-colors"
              ><SwitchButton
            /></el-icon>
          </div>
        </div>
      </header>

      <div
        class="h-12 bg-gray-50 dark:bg-[#09090b] border-b border-gray-200 dark:border-zinc-800 flex items-center px-6 gap-2 shrink-0 z-10 backdrop-blur-sm"
      >
        <div
          class="flex items-center gap-2 overflow-x-auto no-scrollbar flex-1 mr-4"
        >
          <div
            v-for="tag in tagsStore.tags"
            :key="tag.path"
            @click="router.push(tag.fullPath || tag.path)"
            class="group relative flex items-center gap-2 px-3.5 h-8 rounded-lg text-xs font-medium cursor-pointer transition-all duration-200 border select-none whitespace-nowrap"
            :class="
              isTagActive(tag)
                ? 'bg-white dark:bg-[#10b981]/15 text-[#10b981] border-[#10b981]/20 shadow-sm font-bold'
                : 'bg-gray-100 dark:bg-zinc-800/50 text-gray-500 dark:text-gray-400 border-transparent hover:bg-white dark:hover:bg-zinc-800 hover:shadow-sm'
            "
          >
            <span
              v-if="isTagActive(tag)"
              class="w-1.5 h-1.5 rounded-full bg-[#10b981] shadow-[0_0_6px_currentColor]"
            ></span>
            {{ tag.title }}

            <span
              v-if="tagsStore.tags.length > 1"
              @click.stop="tagsStore.removeTag(tag.path)"
              class="ml-1 w-4 h-4 flex items-center justify-center rounded-full opacity-0 group-hover:opacity-100 hover:bg-red-100 dark:hover:bg-red-900/30 hover:text-red-600 transition-all duration-200"
            >
              <svg
                class="w-3 h-3"
                viewBox="0 0 24 24"
                fill="none"
                stroke="currentColor"
                stroke-width="2.5"
                stroke-linecap="round"
                stroke-linejoin="round"
              >
                <line x1="18" y1="6" x2="6" y2="18"></line>
                <line x1="6" y1="6" x2="18" y2="18"></line>
              </svg>
            </span>
          </div>
        </div>

        <el-dropdown trigger="click" @command="handleTagsCommand">
          <button
            class="h-8 w-8 flex items-center justify-center rounded-lg hover:bg-white dark:hover:bg-zinc-800 text-gray-500 transition-colors"
          >
            <el-icon :size="16"><Operation /></el-icon>
          </button>
          <template #dropdown>
            <el-dropdown-menu>
              <el-dropdown-item command="closeOthers"
                >Close Others</el-dropdown-item
              >
              <el-dropdown-item command="closeAll">Close All</el-dropdown-item>
            </el-dropdown-menu>
          </template>
        </el-dropdown>
      </div>

      <main
        class="flex-1 overflow-hidden p-6 relative bg-[#f4f7fe] dark:bg-[#09090b]"
      >
        <router-view v-slot="{ Component }">
          <transition name="fade" mode="out-in">
            <div
              class="h-full w-full overflow-y-auto pr-1 pb-10 scroll-smooth custom-scrollbar"
            >
              <component :is="Component" />
            </div>
          </transition>
        </router-view>
      </main>
    </div>
  </div>
</template>

<script setup>
import { watch } from "vue";
import { useAuthStore } from "../stores/auth";
import { useAppStore } from "../stores/app";
import { useTagsStore } from "../stores/tags";
import { useRouter, useRoute } from "vue-router";
import { Moon, Sunny, SwitchButton, Operation } from "@element-plus/icons-vue";

const authStore = useAuthStore();
const appStore = useAppStore();
const tagsStore = useTagsStore();
const router = useRouter();
const route = useRoute();

watch(
  () => route.path,
  () => {
    tagsStore.addTag(route);
  },
  { immediate: true }
);

// 判断tag是否激活
const isTagActive = (tag) => {
  if (tag.path === "/") {
    return route.path === "/" || route.path === "/dashboard";
  }
  return tag.fullPath === route.fullPath || tag.path === route.path;
};

const handleTagsCommand = (command) => {
  if (command === "closeOthers") tagsStore.closeOthers();
  if (command === "closeAll") tagsStore.closeAll();
};

const handleLogout = () => {
  authStore.logout();
  router.push("/login");
};
</script>

<style scoped>
/* ================= 侧边栏基础布局 ================= */
.sidebar-container {
  /* 优化过渡动画，使折叠更平滑 */
  transition: width 0.3s cubic-bezier(0.2, 0, 0, 1);
  will-change: width;
  border-right: 1px solid rgba(0, 0, 0, 0.05);
}

/* 暗黑模式下侧边栏边框加深，解决“无边框”视觉难受问题 */
.dark .sidebar-container {
  border-right: 1px solid rgba(255, 255, 255, 0.08);
}

.sidebar-expanded {
  width: 260px;
}

.sidebar-collapsed {
  width: 64px;
}

/* ================= 菜单项样式 (核心优化) ================= */
.sidebar-item {
  color: #64748b !important; /* 默认Slate灰 */
  margin-bottom: 4px;
  height: 44px !important;
  line-height: 44px !important;
  border-radius: 8px !important;
  transition: all 0.2s ease;
}

.dark .sidebar-item {
  color: rgba(255, 255, 255, 0.6) !important;
}

.sidebar-item:hover {
  background-color: rgba(16, 185, 129, 0.08) !important; /* 清新绿浅色背景 */
  color: #10b981 !important; /* 清新绿文字 */
}

/* 激活状态 - 清新绿主题 */
.sidebar-item.is-active {
  background: linear-gradient(
    135deg,
    #10b981 0%,
    #059669 100%
  ) !important; /* 绿色渐变 */
  box-shadow: 0 4px 12px rgba(16, 185, 129, 0.3); /* 绿色投影 */
  color: #fff !important;
  font-weight: 500;
}

/* 强制激活状态下的图标变为白色 (修复图表没颜色问题) */
.sidebar-item.is-active :deep(.el-icon) {
  color: #ffffff !important;
}

.dark .sidebar-item.is-active {
  box-shadow: 0 4px 12px rgba(16, 185, 129, 0.2);
}

/* ================= 折叠模式特殊处理 (解决视觉难受问题) ================= */

/* 1. 强制折叠后的菜单宽度固定为64px，防止父容器缩小过程中图标“漂移” */
:deep(.el-menu--collapse) {
  width: 64px !important;
}

/* 2. 折叠后的菜单项样式重置 */
:deep(.el-menu--collapse .el-menu-item) {
  justify-content: center !important;
  padding: 0 !important;
  width: 40px !important; /* 缩小按钮宽度 */
  height: 40px !important;
  margin: 4px auto !important; /* 居中 */
  border-radius: 10px !important;
  display: flex !important;
  align-items: center !important;
}

/* 3. 修复折叠后激活图标可能不居中或颜色不对的问题 */
:deep(.el-menu--collapse .el-menu-item.is-active .el-icon) {
  margin: 0 !important;
  width: 18px !important;
  height: 18px !important;
  color: #ffffff !important; /* 确保是白色 */
}

/* 4. 隐藏折叠模式下的文字和箭头 */
:deep(.el-menu--collapse .el-menu-item .el-menu-item__title),
:deep(.el-menu--collapse .el-sub-menu__icon-arrow) {
  display: none !important;
}

/* ================= 头部与用户信息隐显动画 ================= */
.sidebar-title,
.sidebar-user-info {
  white-space: nowrap;
  overflow: hidden;
  opacity: 1;
  transform-origin: left;
  transition: opacity 0.2s ease, transform 0.2s ease, max-width 0.3s ease;
}

.sidebar-title-hidden,
.sidebar-user-info-hidden {
  opacity: 0 !important;
  transform: scale(0.95);
  max-width: 0 !important;
  pointer-events: none;
}

.sidebar-title-visible,
.sidebar-user-info-visible {
  max-width: 200px;
  opacity: 1;
}

/* ================= 滚动条优化 ================= */
.custom-sidebar-scroll {
  height: calc(100% - 130px); /* 减去Logo区和用户区的高度 */
}

.no-scrollbar::-webkit-scrollbar {
  display: none;
}
.no-scrollbar {
  -ms-overflow-style: none;
  scrollbar-width: none;
}

.custom-scrollbar::-webkit-scrollbar {
  width: 5px;
  height: 5px;
}
.custom-scrollbar::-webkit-scrollbar-thumb {
  @apply bg-gray-300 dark:bg-gray-700 rounded-full;
}
.custom-scrollbar::-webkit-scrollbar-track {
  @apply bg-transparent;
}
</style>
