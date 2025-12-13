<template>
  <div class="h-full flex flex-col gap-4 bg-slate-50 p-4">
    <div
      class="bg-white/80 dark:bg-gray-800/90 p-4 rounded-xl shadow-sm border border-gray-100 dark:border-gray-700 flex justify-between items-center backdrop-blur-md sticky top-0 z-10"
    >
      <div class="flex items-center gap-3">
        <div class="p-2 bg-teal-50 dark:bg-teal-900/30 rounded-lg">
          <el-icon class="text-teal-600 dark:text-teal-400 text-xl"
            ><DataAnalysis
          /></el-icon>
        </div>
        <div>
          <h2 class="text-base font-bold text-gray-800 dark:text-white">
            智能数据助手
          </h2>
          <p class="text-xs text-gray-400">基于 NL2SQL 技术 · 支持多数据源</p>
        </div>
      </div>

      <div
        class="flex items-center gap-3 bg-gray-50 dark:bg-gray-900 p-1 rounded-lg"
      >
        <span class="text-xs text-gray-500 pl-2">数据源:</span>
        <el-select
          v-model="currentSourceId"
          placeholder="请选择数据源"
          size="small"
          class="w-48"
          effect="light"
        >
          <el-option
            v-for="item in dataSourceList"
            :key="item.id"
            :label="item.name"
            :value="item.id"
          />
        </el-select>
      </div>
    </div>

    <div
      class="flex-1 overflow-y-auto bg-white/60 dark:bg-gray-800/60 rounded-xl shadow-sm border border-gray-100 dark:border-gray-700 p-6 space-y-6 relative scroll-smooth"
      ref="chatContainer"
    >
      <div
        v-if="messages.length === 0"
        class="absolute inset-0 flex flex-col items-center justify-center text-gray-400 opacity-60 pointer-events-none"
      >
        <div class="bg-teal-50 dark:bg-gray-700 p-6 rounded-full mb-4">
          <el-icon :size="48" class="text-teal-600"><ChatDotRound /></el-icon>
        </div>
        <p class="font-medium text-gray-600 dark:text-gray-300">
          有什么可以帮您？
        </p>
        <p class="text-sm mt-2">
          试着问：<span
            class="bg-gray-100 dark:bg-gray-700 px-2 py-1 rounded text-xs mx-1 font-mono text-teal-600"
            >查询今天心内科挂号人数</span
          >
        </p>
      </div>

      <div
        v-for="(msg, index) in messages"
        :key="index"
        class="flex flex-col gap-2 transition-all duration-300"
      >
        <div
          v-if="msg.role === 'user'"
          class="flex justify-end animate-fade-in-right"
        >
          <div
            class="bg-teal-600 text-white px-5 py-3 rounded-2xl rounded-tr-sm max-w-[80%] shadow-md text-sm leading-relaxed"
          >
            {{ msg.content }}
          </div>
          <div
            class="w-8 h-8 rounded-full bg-teal-100 ml-2 flex items-center justify-center border-2 border-white shadow-sm flex-shrink-0"
          >
            <el-icon class="text-teal-600"><User /></el-icon>
          </div>
        </div>

        <div v-else class="flex justify-start max-w-[95%] animate-fade-in-left">
          <div
            class="w-8 h-8 rounded-full bg-indigo-100 mr-2 flex items-center justify-center border-2 border-white shadow-sm flex-shrink-0"
          >
            <el-icon class="text-indigo-600"><Service /></el-icon>
          </div>

          <div
            class="bg-white dark:bg-gray-700/50 border border-gray-200 dark:border-gray-600 rounded-2xl rounded-tl-sm p-5 w-full shadow-sm"
          >
            <div
              v-if="msg.loading"
              class="flex items-center gap-2 text-teal-600"
            >
              <el-icon class="is-loading"><Loading /></el-icon>
              <span class="text-sm">AI 正在生成 SQL 并查询数据库...</span>
            </div>

            <div v-else-if="msg.error" class="text-red-500">
              <div class="flex items-center gap-2 font-bold mb-2 text-sm">
                <el-icon><CircleCloseFilled /></el-icon> 查询失败
              </div>
              <div
                class="text-xs bg-red-50 dark:bg-red-900/20 p-3 rounded border border-red-100 dark:border-red-900/50 leading-relaxed"
              >
                {{ msg.error }}
                <div v-if="msg.sql" class="mt-2 pt-2 border-t border-red-200">
                  <span class="font-bold">尝试生成的 SQL:</span>
                  <code class="block mt-1 bg-red-100 p-1 rounded font-mono">{{
                    msg.sql
                  }}</code>
                </div>
              </div>
            </div>

            <div v-else class="space-y-4">
              <el-collapse accordion class="custom-collapse">
                <el-collapse-item name="1">
                  <template #title>
                    <div
                      class="flex items-center gap-2 text-xs text-gray-400 hover:text-teal-600 transition-colors"
                    >
                      <el-icon><Platform /></el-icon>
                      <span>生成的 SQL 语句 (点击查看)</span>
                    </div>
                  </template>
                  <div
                    class="bg-[#1e1e1e] text-green-400 p-3 rounded-md text-xs font-mono overflow-x-auto mt-2 border border-gray-700 shadow-inner"
                  >
                    {{ msg.sql }}
                  </div>
                </el-collapse-item>
              </el-collapse>

              <div v-if="msg.data && msg.data.length > 0">
                <el-table
                  :data="msg.data"
                  size="small"
                  border
                  stripe
                  highlight-current-row
                  class="rounded-lg overflow-hidden shadow-sm"
                  max-height="400"
                  :header-cell-style="{
                    background: '#f8fafc',
                    color: '#475569',
                  }"
                >
                  <el-table-column
                    v-for="col in msg.columns"
                    :key="col"
                    :prop="col"
                    :label="col"
                    min-width="120"
                    show-overflow-tooltip
                  />
                </el-table>
                <div class="flex justify-between items-center mt-2">
                  <span class="text-xs text-gray-400"
                    >查询耗时: {{ msg.duration || "0.2s" }}</span
                  >
                  <span
                    class="text-xs font-medium text-teal-700 bg-teal-50 px-2 py-1 rounded border border-teal-100"
                    >共 {{ msg.data.length }} 条结果</span
                  >
                </div>
              </div>

              <div
                v-else
                class="flex items-center gap-2 text-gray-500 text-sm italic bg-gray-50 dark:bg-gray-800 p-3 rounded border border-gray-100"
              >
                <el-icon><InfoFilled /></el-icon>
                <span>AI 执行了查询，但未找到匹配的数据。</span>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>

    <div
      class="bg-white dark:bg-gray-800 p-4 rounded-xl shadow-[0_-4px_20px_rgba(0,0,0,0.05)] border border-gray-100 dark:border-gray-700 z-10"
    >
      <div class="relative">
        <el-input
          v-model="inputQuery"
          placeholder="请输入您的问题，支持自然语言 (例如: 呼吸科有多少医生?)"
          @keyup.enter="handleSend"
          :disabled="loading"
          size="large"
          class="custom-input"
        >
          <template #prefix>
            <el-icon class="text-gray-400"><Search /></el-icon>
          </template>
        </el-input>
        <el-button
          type="primary"
          color="#0d9488"
          :loading="loading"
          @click="handleSend"
          class="absolute right-1 top-1 bottom-1 !rounded-lg px-6 font-medium shadow-teal-200 shadow-md transition-transform active:scale-95"
        >
          发送
        </el-button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, nextTick, onMounted } from "vue";
import { ElMessage } from "element-plus";
import { sendAiQuery } from "../../api/ai";
// 👇 1. 引入元数据API，用于获取数据源列表
import { metadataApi } from "../../api/metadata";

// --- 状态管理 ---
const currentSourceId = ref(null);
const inputQuery = ref("");
const loading = ref(false);
const chatContainer = ref(null);
const messages = ref([]);

// 👇 2. 状态改为默认为空，等待 API 加载
const dataSourceList = ref([]);

// --- 初始化 ---
onMounted(async () => {
  await loadDataSourceList();
});

// 👇 3. 新增：从后端加载真实的数据源列表
const loadDataSourceList = async () => {
  try {
    const list = await metadataApi.getDataSources();
    dataSourceList.value = list;

    // 智能默认选中：
    // 优先选中名为 "本地测试库" 的源（即你刚才配置的那个）
    // 如果找不到，就默认选中最新的一个
    if (list.length > 0) {
      const target =
        list.find((item) => item.name.includes("本地测试库")) ||
        list[list.length - 1];
      currentSourceId.value = target.id;
    }
  } catch (error) {
    console.error("加载数据源列表失败", error);
    ElMessage.error("无法加载数据源列表");
  }
};

// --- 发送逻辑 (保持不变) ---
const handleSend = async () => {
  const content = inputQuery.value.trim();
  if (!content) return;

  if (!currentSourceId.value) {
    ElMessage.warning("请先选择一个数据源");
    return;
  }

  messages.value.push({ role: "user", content });
  inputQuery.value = "";

  const aiMsgIndex =
    messages.value.push({
      role: "ai",
      loading: true,
      sql: "",
      data: [],
      columns: [],
      error: null,
    }) - 1;

  scrollToBottom();
  loading.value = true;

  try {
    const res = await sendAiQuery({
      question: content,
      source_id: currentSourceId.value,
    });

    const aiMsg = messages.value[aiMsgIndex];
    aiMsg.loading = false;
    const payload = res.data || {};

    if (res.code === 200) {
      aiMsg.sql = payload.sql || "";
      aiMsg.columns = payload.columns || [];
      aiMsg.data = payload.rows || [];
      // 如果后端有返回总结 (answer)，也显示出来
      if (payload.answer) {
        // 这里你可以决定怎么展示 summary，目前简单起见可以不展示，或者加个字段
      }
    } else {
      aiMsg.error = res.message || "查询执行失败";
      if (payload.sql) aiMsg.sql = payload.sql;
    }
  } catch (error) {
    console.error("AI Query Error:", error);
    const aiMsg = messages.value[aiMsgIndex];
    aiMsg.loading = false;
    aiMsg.error = error.message || "服务器连接异常";
  } finally {
    loading.value = false;
    scrollToBottom();
  }
};

const scrollToBottom = async () => {
  await nextTick();
  if (chatContainer.value) {
    chatContainer.value.scrollTo({
      top: chatContainer.value.scrollHeight,
      behavior: "smooth",
    });
  }
};
</script>

<style scoped>
/* 针对 Element Plus 组件的样式微调 */
.custom-input :deep(.el-input__wrapper) {
  border-radius: 0.75rem; /* rounded-xl */
  padding-right: 6rem; /* 为按钮留出空间 */
  box-shadow: none;
  background-color: #f8fafc; /* bg-slate-50 */
  transition: all 0.3s;
}

.custom-input :deep(.el-input__wrapper:hover) {
  background-color: #f1f5f9;
}

.custom-input :deep(.el-input__wrapper.is-focus) {
  background-color: #ffffff;
  box-shadow: 0 0 0 2px #0d9488 inset; /* Focus ring color */
}

/* 单选框样式优化 */
.source-radio :deep(.el-radio-button__inner) {
  border: none;
  background: transparent;
  padding: 6px 12px;
  font-size: 12px;
  border-radius: 6px;
  color: #64748b;
  transition: all 0.2s;
}

.source-radio
  :deep(.el-radio-button__original-radio:checked + .el-radio-button__inner) {
  background-color: #ffffff;
  color: #0d9488;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);
  font-weight: 600;
}

/* 折叠面板去边框 */
.custom-collapse :deep(.el-collapse-item__header) {
  background-color: transparent;
  height: 32px;
  border-bottom: none;
  font-size: 12px;
}
.custom-collapse :deep(.el-collapse-item__wrap) {
  background-color: transparent;
  border-bottom: none;
}
.custom-collapse :deep(.el-collapse-item__content) {
  padding-bottom: 0;
}

/* 进场动画 */
@keyframes fadeInRight {
  from {
    opacity: 0;
    transform: translateX(20px);
  }
  to {
    opacity: 1;
    transform: translateX(0);
  }
}
@keyframes fadeInLeft {
  from {
    opacity: 0;
    transform: translateX(-20px);
  }
  to {
    opacity: 1;
    transform: translateX(0);
  }
}
.animate-fade-in-right {
  animation: fadeInRight 0.3s ease-out;
}
.animate-fade-in-left {
  animation: fadeInLeft 0.3s ease-out;
}
</style>
