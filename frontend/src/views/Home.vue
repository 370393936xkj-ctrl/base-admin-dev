<template>
  <div class="flex flex-col gap-5 h-full">
    <div
      class="hero-card relative overflow-hidden rounded-2xl border border-border p-6 shadow-sm transition-colors shrink-0 bg-white dark:bg-[#18181b] dark:border-zinc-800"
    >
      <div
        class="absolute inset-0 opacity-20 bg-[url('https://grainy-gradients.vercel.app/noise.svg')] brightness-100 contrast-150 mix-blend-overlay"
      ></div>
      <div
        class="absolute top-0 right-0 w-[400px] h-[400px] rounded-full blur-[100px] pointer-events-none bg-teal-100/60 dark:bg-primary/20 mix-blend-multiply dark:mix-blend-screen"
      ></div>

      <div
        class="relative z-10 flex flex-col justify-between gap-4 md:flex-row md:items-center"
      >
        <div class="space-y-1">
          <h2
            class="text-2xl font-bold tracking-tight text-foreground md:text-3xl drop-shadow-sm"
          >
            Ready to <span class="text-primary font-black">Build.</span>
          </h2>
          <p
            class="text-sm text-muted-foreground md:text-base max-w-[500px] font-medium leading-relaxed"
          >
            Base-Admin v1.0.0 is running perfectly.
          </p>
        </div>
        <div class="flex items-center gap-3">
          <button class="btn-doc">Documentation</button>
          <button class="btn-start">Start Development</button>
        </div>
      </div>
    </div>

    <div class="grid grid-cols-1 gap-4 md:grid-cols-4 shrink-0">
      <div
        v-for="(item, index) in metrics"
        :key="index"
        class="metric-card group bg-card border border-border dark:border-zinc-800 p-5 rounded-xl shadow-sm hover:border-primary/40 transition-all relative overflow-hidden"
      >
        <!-- 背景水印网格图案 -->
        <div
          class="absolute inset-0 opacity-[0.03] dark:opacity-[0.05] bg-[linear-gradient(rgba(0,0,0,0.1)_1px,transparent_1px),linear-gradient(90deg,rgba(0,0,0,0.1)_1px,transparent_1px)] dark:bg-[linear-gradient(rgba(255,255,255,0.1)_1px,transparent_1px),linear-gradient(90deg,rgba(255,255,255,0.1)_1px,transparent_1px)] bg-[size:12px_12px]"
        ></div>
        
        <!-- 角落装饰性渐变光晕 -->
        <div
          class="absolute top-0 right-0 w-24 h-24 rounded-full blur-3xl opacity-20 group-hover:opacity-30 transition-opacity pointer-events-none"
          :class="`bg-${item.themeColor}-400/30`"
        ></div>
        
        <!-- 微妙的背景渐变 -->
        <div
          class="absolute inset-0 bg-gradient-to-br from-transparent via-transparent to-transparent opacity-0 group-hover:opacity-100 transition-opacity"
          :class="`via-${item.themeColor}-500/5`"
        ></div>

        <div class="relative z-10 flex justify-between items-start">
          <div>
            <p
              class="text-[10px] font-bold text-muted-foreground uppercase tracking-wider mb-1"
            >
              {{ item.label }}
            </p>
            <h3 class="text-2xl font-bold text-foreground tracking-tight">
              {{ item.value }}
            </h3>
          </div>
          <div
            class="flex h-8 w-8 items-center justify-center rounded-lg transition-all group-hover:scale-110 group-hover:rotate-3"
            :class="`bg-${item.themeColor}-50 text-${item.themeColor}-600 dark:bg-${item.themeColor}-900/20 dark:text-${item.themeColor}-400`"
          >
            <component :is="item.icon" class="w-4 h-4" />
          </div>
        </div>

        <!-- 增强的曲线图 -->
        <div
          class="absolute bottom-0 left-0 right-0 h-20 opacity-30 group-hover:opacity-50 transition-all duration-500 overflow-hidden"
        >
          <svg
            viewBox="0 0 100 40"
            class="w-full h-full fill-none"
            preserveAspectRatio="none"
          >
            <!-- 渐变定义 -->
            <defs>
              <linearGradient :id="`gradient-${index}`" x1="0%" y1="0%" x2="0%" y2="100%">
                <stop offset="0%" :style="`stop-color: ${getThemeColorHex(item.themeColor)}; stop-opacity: 0.3`" />
                <stop offset="100%" :style="`stop-color: ${getThemeColorHex(item.themeColor)}; stop-opacity: 0.05`" />
              </linearGradient>
            </defs>
            <!-- 填充区域（带渐变） -->
            <path
              :d="item.chartArea"
              :fill="`url(#gradient-${index})`"
              class="chart-area"
            />
            <!-- 主线条（更粗、更明显） -->
            <path
              :d="item.chartPath"
              vector-effect="non-scaling-stroke"
              stroke-linecap="round"
              stroke-linejoin="round"
              stroke-width="2.5"
              fill="none"
              :class="`stroke-${item.themeColor}-500 dark:stroke-${item.themeColor}-400`"
              class="chart-line group-hover:stroke-[3px] transition-all"
            />
          </svg>
        </div>

        <div class="relative z-10 mt-3 flex items-center gap-1.5">
          <span
            class="text-[10px] font-bold px-1.5 py-0.5 rounded"
            :class="
              item.trend > 0
                ? 'bg-teal-50 text-teal-700 dark:bg-teal-900/30 dark:text-teal-400'
                : 'bg-rose-50 text-rose-700 dark:bg-rose-900/30 dark:text-rose-400'
            "
          >
            {{ item.trend > 0 ? "+" : "" }}{{ item.trend }}%
          </span>
          <span class="text-[10px] text-muted-foreground font-medium"
            >vs last month</span
          >
        </div>
      </div>
    </div>

    <div class="grid grid-cols-1 gap-4 lg:grid-cols-3 flex-1 min-h-0">
      <div
        class="profile-card group relative flex flex-col justify-center bg-card border border-border dark:border-zinc-800 rounded-xl p-5 shadow-sm overflow-hidden"
      >
        <!-- 渐变背景 -->
        <div
          class="absolute inset-0 bg-gradient-to-br from-primary/10 via-primary/5 to-transparent opacity-50 dark:opacity-30"
        ></div>
        
        <!-- 网格装饰图案 -->
        <div
          class="absolute inset-0 opacity-[0.03] dark:opacity-[0.05] bg-[linear-gradient(rgba(0,0,0,0.1)_1px,transparent_1px),linear-gradient(90deg,rgba(0,0,0,0.1)_1px,transparent_1px)] dark:bg-[linear-gradient(rgba(255,255,255,0.1)_1px,transparent_1px),linear-gradient(90deg,rgba(255,255,255,0.1)_1px,transparent_1px)] bg-[size:16px_16px]"
        ></div>
        
        <!-- 圆形装饰图案 -->
        <div
          class="absolute top-0 right-0 w-32 h-32 rounded-full blur-3xl opacity-20 bg-primary/30 pointer-events-none"
        ></div>
        <div
          class="absolute bottom-0 left-0 w-24 h-24 rounded-full blur-2xl opacity-15 bg-teal-400/20 pointer-events-none"
        ></div>

        <div class="relative z-10 flex items-center gap-4 mb-4">
          <div class="relative shrink-0">
            <!-- 多层边框头像 -->
            <div
              class="w-16 h-16 rounded-full p-[3px] bg-gradient-to-tr from-primary via-teal-400 to-teal-200 shadow-lg group-hover:shadow-xl transition-shadow"
            >
              <div class="w-full h-full rounded-full p-[2px] bg-card">
                <img
                  src="https://cube.elemecdn.com/0/88/03b0d39583f48206768a7534e55bcpng.png"
                  class="w-full h-full rounded-full object-cover"
                />
              </div>
            </div>
            <!-- 状态指示器（带动画） -->
            <div
              class="absolute bottom-0 right-0 w-4 h-4 bg-primary border-[3px] border-card rounded-full shadow-lg status-indicator"
            >
              <div
                class="absolute inset-0 rounded-full bg-primary animate-ping opacity-75"
              ></div>
            </div>
            <!-- 头像光晕效果 -->
            <div
              class="absolute inset-0 rounded-full bg-primary/20 blur-xl opacity-0 group-hover:opacity-50 transition-opacity"
            ></div>
          </div>
          <div class="flex-1">
            <h3 class="text-base font-bold text-foreground mb-0.5">Hi, Admin</h3>
            <div class="flex items-center gap-2">
              <span class="text-xs text-muted-foreground">Super Administrator</span>
              <span
                class="px-1.5 py-0.5 text-[10px] font-bold rounded bg-primary/10 text-primary border border-primary/20"
              >
                VIP
              </span>
            </div>
          </div>
        </div>
        
        <!-- 信息卡片块 -->
        <div class="relative z-10 space-y-3">
          <div
            class="flex justify-between items-center p-2.5 rounded-lg bg-background/50 dark:bg-background/30 border border-border/50 backdrop-blur-sm"
          >
            <div class="flex items-center gap-2">
              <div
                class="w-6 h-6 rounded-md flex items-center justify-center bg-primary/10 text-primary"
              >
                <el-icon :size="12"><Timer /></el-icon>
              </div>
              <span class="text-xs text-muted-foreground">Last Login</span>
            </div>
            <span class="text-xs font-mono text-foreground font-semibold"
              >Today, 09:41 AM</span
            >
          </div>
          
          <!-- 增强的进度条 -->
          <div class="space-y-1.5">
            <div class="flex justify-between items-center">
              <span class="text-xs text-muted-foreground font-medium">Profile Completion</span>
              <span class="text-xs font-bold text-foreground">75%</span>
            </div>
            <div class="relative w-full h-2 bg-muted/60 rounded-full overflow-hidden">
              <!-- 进度条背景渐变 -->
              <div
                class="absolute inset-0 bg-gradient-to-r from-primary via-teal-400 to-primary bg-[length:200%_100%] animate-shimmer h-full w-[75%] rounded-full"
              ></div>
              <!-- 进度条光晕 -->
              <div
                class="absolute top-0 left-0 h-full w-[75%] bg-primary/30 blur-sm rounded-full"
              ></div>
            </div>
          </div>
        </div>
      </div>

      <div
        class="bento-card flex flex-col min-h-0 bg-card border border-border dark:border-zinc-800 rounded-xl p-5 shadow-sm"
      >
        <h3
          class="text-sm font-bold text-foreground flex items-center gap-2 mb-3 shrink-0"
        >
          <div class="w-2 h-2 rounded-full bg-blue-500 animate-pulse"></div>
          Tech Stack
        </h3>
        <div class="space-y-2">
          <div
            v-for="(tech, i) in techItems"
            :key="i"
            class="flex items-center justify-between rounded-lg bg-muted/40 px-3 py-2 border border-transparent hover:border-border/50 transition-all"
          >
            <div class="flex items-center gap-2">
              <div class="w-1.5 h-1.5 rounded-full" :class="tech.color"></div>
              <span class="text-sm font-medium text-foreground/90">{{
                tech.name
              }}</span>
            </div>
            <span
              class="text-[10px] font-mono text-muted-foreground bg-background px-1.5 py-0.5 rounded border border-border/50"
              >{{ tech.ver }}</span
            >
          </div>
        </div>
      </div>

      <div
        class="bento-card group relative overflow-hidden flex flex-col justify-between bg-white border-border dark:bg-[#18181b] dark:border-zinc-800 rounded-xl p-5 shadow-sm"
      >
        <div
          class="absolute inset-0 bg-[linear-gradient(rgba(0,0,0,0.03)_1px,transparent_1px),linear-gradient(90deg,rgba(0,0,0,0.03)_1px,transparent_1px)] dark:bg-[linear-gradient(rgba(255,255,255,0.03)_1px,transparent_1px),linear-gradient(90deg,rgba(255,255,255,0.03)_1px,transparent_1px)] bg-[size:20px_20px]"
        ></div>

        <div class="relative z-10">
          <div
            class="w-10 h-10 rounded-lg flex items-center justify-center mb-4 border transition-colors bg-primary/10 text-primary border-primary/20"
          >
            <el-icon :size="20"><Cpu /></el-icon>
          </div>
          <h3 class="text-base font-bold text-foreground tracking-tight">
            Code Generator
          </h3>
          <p class="text-xs text-muted-foreground mt-2 leading-relaxed">
            Focus on business logic.<br />Let AI handle the CRUD.
          </p>
        </div>

        <button
          class="w-full flex items-center justify-between rounded-lg px-4 py-2.5 text-xs font-bold transition-all active:scale-95 border mt-4 bg-muted/30 text-muted-foreground border-border hover:bg-primary hover:text-white hover:border-primary"
        >
          <span>Open Generator</span>
          <el-icon><Right /></el-icon>
        </button>
      </div>
    </div>
  </div>
</template>

<script setup>
// Script 保持不变，包含 metrics 和 techItems 数据
import { Check, Timer, User, Coin, Cpu, Right } from "@element-plus/icons-vue";

// 获取主题颜色的十六进制值
const getThemeColorHex = (color) => {
  const colorMap = {
    teal: '#14b8a6',
    blue: '#3b82f6',
    orange: '#f97316',
    purple: '#a855f7',
  };
  return colorMap[color] || '#14b8a6';
};

const metrics = [
  {
    label: "System",
    value: "Healthy",
    icon: Check,
    themeColor: "teal",
    trend: 12,
    chartPath: "M0 25 Q 25 10, 50 25 T 100 20",
    chartArea: "M0 25 Q 25 10, 50 25 T 100 20 V 40 H 0 Z",
  },
  {
    label: "Latency",
    value: "24ms",
    icon: Timer,
    themeColor: "blue",
    trend: -5,
    chartPath: "M0 10 Q 40 5, 60 25 T 100 30",
    chartArea: "M0 10 Q 40 5, 60 25 T 100 30 V 40 H 0 Z",
  },
  {
    label: "Users",
    value: "1.2k",
    icon: User,
    themeColor: "orange",
    trend: 24,
    chartPath: "M0 35 Q 40 30, 60 15 T 100 5",
    chartArea: "M0 35 Q 40 30, 60 15 T 100 5 V 40 H 0 Z",
  },
  {
    label: "Queries",
    value: "8.5k",
    icon: Coin,
    themeColor: "purple",
    trend: 8,
    chartPath: "M0 20 Q 20 5, 40 20 T 80 20 T 100 10",
    chartArea: "M0 20 Q 20 5, 40 20 T 80 20 T 100 10 V 40 H 0 Z",
  },
];

const techItems = [
  { name: "Vue.js", ver: "3.4", color: "bg-emerald-500" },
  { name: "Tailwind", ver: "3.4", color: "bg-sky-500" },
  { name: "Python", ver: "3.12", color: "bg-yellow-500" },
  { name: "FastAPI", ver: "Latest", color: "bg-indigo-500" },
  { name: "Tortoise", ver: "Async", color: "bg-purple-500" },
];
</script>

<style scoped>
.btn-doc {
  @apply h-9 px-4 rounded-lg border border-input bg-background text-foreground text-xs font-bold transition-all hover:bg-muted active:scale-95 shadow-none;
}
.btn-start {
  @apply h-9 px-4 rounded-lg bg-primary text-white text-xs font-bold transition-all hover:bg-primary/90 hover:-translate-y-0.5 active:translate-y-0 shadow-none;
}

/* Custom Scrollbar */
.custom-scrollbar::-webkit-scrollbar {
  width: 4px;
}
.custom-scrollbar::-webkit-scrollbar-thumb {
  @apply bg-border rounded-full;
}
.custom-scrollbar::-webkit-scrollbar-track {
  @apply bg-transparent;
}

/* Metric卡片增强样式 */
.metric-card {
  @apply transition-all duration-300;
}

.metric-card:hover {
  @apply shadow-lg -translate-y-0.5;
}

.chart-area {
  transition: opacity 0.3s ease;
}

.chart-line {
  transition: stroke-width 0.3s ease;
}

/* 个人信息卡片样式 */
.profile-card {
  @apply transition-all duration-300;
}

.profile-card:hover {
  @apply shadow-lg;
}

.status-indicator {
  border-width: 3px;
  animation: pulse-ring 2s cubic-bezier(0.4, 0, 0.6, 1) infinite;
}

@keyframes pulse-ring {
  0%, 100% {
    opacity: 1;
  }
  50% {
    opacity: 0.5;
  }
}

/* 进度条闪烁动画 */
@keyframes shimmer {
  0% {
    background-position: -200% 0;
  }
  100% {
    background-position: 200% 0;
  }
}

.animate-shimmer {
  animation: shimmer 3s ease-in-out infinite;
}

/* 头像边框动画 */
.profile-card .relative.shrink-0:hover .w-16 {
  transform: scale(1.05);
  transition: transform 0.3s ease;
}
</style>
