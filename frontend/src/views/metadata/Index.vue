<template>
  <div
    class="h-[calc(100vh-100px)] flex gap-4 p-4 overflow-hidden bg-[#f4f7fe] dark:bg-[#09090b]"
  >
    <div
      class="w-72 flex flex-col bg-white dark:bg-[#111827] rounded-xl shadow-sm border border-gray-100 dark:border-white/10 overflow-hidden transition-all duration-300"
    >
      <div
        class="p-4 border-b border-gray-100 dark:border-white/10 bg-white dark:bg-[#111827] sticky top-0 z-10"
      >
        <h3
          class="text-sm font-bold text-gray-700 dark:text-gray-200 mb-3 flex items-center gap-2"
        >
          <el-icon class="text-teal-600"><FolderOpened /></el-icon>
          数据表 ({{ filteredTables.length }})
        </h3>
        <el-input
          v-model="searchQuery"
          placeholder="搜索表名..."
          prefix-icon="Search"
          clearable
          class="w-full"
        />
      </div>

      <el-scrollbar class="flex-1">
        <ul class="p-2 space-y-1">
          <li
            v-for="table in filteredTables"
            :key="table.id"
            @click="activeTableId = table.id"
            class="group flex items-center justify-between px-3 py-2.5 rounded-lg cursor-pointer transition-all duration-200 text-sm"
            :class="[
              activeTableId === table.id
                ? 'bg-teal-50 text-teal-700 dark:bg-teal-900/20 dark:text-teal-400 font-medium ring-1 ring-teal-200 dark:ring-teal-800'
                : 'text-gray-600 dark:text-gray-400 hover:bg-gray-50 dark:hover:bg-gray-800',
            ]"
          >
            <div class="flex items-center gap-2 truncate">
              <el-icon
                :class="table.is_view ? 'text-orange-400' : 'text-blue-400'"
              >
                <component :is="table.is_view ? 'View' : 'Grid'" />
              </el-icon>
              <span class="truncate">{{ table.name }}</span>
            </div>
            <span
              v-if="table.business_name"
              class="text-xs px-1.5 py-0.5 rounded bg-gray-100 dark:bg-gray-700 text-gray-500 scale-90"
            >
              {{ table.business_name }}
            </span>
          </li>
        </ul>
      </el-scrollbar>
    </div>

    <div
      class="flex-1 flex flex-col bg-white dark:bg-[#111827] rounded-xl shadow-sm border border-gray-100 dark:border-white/10 overflow-hidden"
    >
      <div
        v-if="currentTable"
        class="p-6 border-b border-gray-100 dark:border-white/10 bg-gradient-to-r from-teal-50/50 to-transparent dark:from-teal-900/10"
      >
        <div class="flex items-center justify-between">
          <div>
            <h1
              class="text-2xl font-bold text-gray-800 dark:text-white flex items-center gap-3"
            >
              {{ currentTable.name }}
              <el-tag
                v-if="currentTable.is_view"
                type="warning"
                effect="plain"
                round
                size="small"
                >VIEW</el-tag
              >
              <el-tag v-else type="primary" effect="plain" round size="small"
                >TABLE</el-tag
              >
            </h1>
            <p class="text-gray-500 mt-2 text-sm flex items-center gap-4">
              <span class="flex items-center gap-1">
                <el-icon><info-filled /></el-icon>
                {{ currentTable.original_comment || "暂无数据库原始注释" }}
              </span>
            </p>
          </div>

          <div
            class="flex items-center gap-2 bg-white dark:bg-gray-800 px-3 py-1.5 rounded-full border border-gray-200 dark:border-gray-700"
          >
            <span class="text-sm text-gray-600 dark:text-gray-400"
              >允许 AI 查询</span
            >
            <el-switch
              v-model="currentTable.is_active_for_ai"
              :loading="switchLoading"
              style="--el-switch-on-color: #009688"
              @change="handleTableSwitchChange"
            />
          </div>

          <el-button
            type="primary"
            plain
            class="!border-teal-500 !text-teal-600 hover:!bg-teal-50"
          >
            <template #icon><MagicStick /></template>
            AI 自动补全注释 (Coming Soon)
          </el-button>
        </div>
      </div>

      <div v-if="currentTable" class="flex-1 overflow-hidden p-4">
        <el-table
          :data="currentTable.columns"
          height="100%"
          style="width: 100%"
          :header-cell-style="{ background: 'transparent', color: '#6b7280' }"
          row-key="id"
        >
          <el-table-column label="物理字段" min-width="150">
            <template #default="{ row }">
              <div class="flex items-center gap-2">
                <span
                  class="font-mono text-gray-700 dark:text-gray-300 font-medium"
                  >{{ row.name }}</span
                >
                <el-icon v-if="row.is_pk" class="text-yellow-500" title="主键"
                  ><Key
                /></el-icon>
              </div>
              <div class="text-xs text-gray-400">{{ row.field_type }}</div>
            </template>
          </el-table-column>

          <el-table-column label="业务含义 (Prompt)" min-width="200">
            <template #default="{ row }">
              <div class="relative group">
                <el-input
                  v-model="row.comment"
                  placeholder="请输入业务含义..."
                  size="small"
                  class="w-full transition-all"
                  @blur="handleUpdate(row)"
                  @keyup.enter="$event.target.blur()"
                >
                  <template #prefix>
                    <el-icon
                      v-if="row.updating"
                      class="is-loading text-teal-500"
                      ><Loading
                    /></el-icon>
                    <el-icon
                      v-else-if="row.updateSuccess"
                      class="text-green-500"
                      ><Check
                    /></el-icon>
                    <el-icon v-else class="text-gray-400"><EditPen /></el-icon>
                  </template>
                </el-input>
              </div>
            </template>
          </el-table-column>

          <el-table-column label="枚举/采样值" min-width="180">
            <template #default="{ row }">
              <el-input
                v-model="row.sample_values"
                placeholder="例如: 1=男, 2=女"
                size="small"
                @blur="handleUpdate(row)"
              />
            </template>
          </el-table-column>
        </el-table>
      </div>

      <div
        v-else
        class="flex-1 flex items-center justify-center flex-col text-gray-400"
      >
        <el-icon :size="64" class="mb-4 text-gray-200 dark:text-gray-700"
          ><DataBoard
        /></el-icon>
        <p>请在左侧选择一张数据表</p>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from "vue";
// import {
//   Search,
//   FolderOpened,
//   View,
//   Grid,
//   Key,
//   EditPen,
//   Check,
//   Loading,
//   MagicStick,
//   InfoFilled,
//   DataBoard,
// } from "element-plus/icons-vue";
import { ElMessage } from "element-plus";
import { metadataApi } from "../../api/metadata"; // 引入刚才写的API

// 状态
const loading = ref(false);
const searchQuery = ref("");
const activeTableId = ref(null);
const dataSource = ref({ tables: [] });
const switchLoading = ref(false);
// 初始化加载
onMounted(async () => {
  await fetchDataSource(1); // 假设 sourceId 固定为 1，实际可从路由参数取
});

// 获取数据
const fetchDataSource = async (id) => {
  loading.value = true;
  try {
    const res = await metadataApi.getDataSource(id);
    dataSource.value = res;
    // 默认选中第一张表
    if (res.tables.length > 0) {
      activeTableId.value = res.tables[0].id;
    }
  } catch (error) {
    console.error(error);
    ElMessage.error("无法加载元数据，请检查后端服务");
  } finally {
    loading.value = false;
  }
};

// 计算属性：左侧列表搜索过滤
const filteredTables = computed(() => {
  if (!searchQuery.value) return dataSource.value.tables;
  const q = searchQuery.value.toLowerCase();
  return dataSource.value.tables.filter(
    (t) =>
      t.name.toLowerCase().includes(q) ||
      (t.business_name && t.business_name.toLowerCase().includes(q))
  );
});

// 计算属性：当前选中的表对象
const currentTable = computed(() => {
  return dataSource.value.tables.find((t) => t.id === activeTableId.value);
});

// 核心逻辑：单行更新
const handleUpdate = async (row) => {
  // 简单的防抖：如果内容没变，不发请求
  // (实际生产建议对比 oldValue，这里简化处理)

  row.updating = true;
  row.updateSuccess = false;

  try {
    await metadataApi.updateColumn(row.id, {
      comment: row.comment,
      sample_values: row.sample_values,
    });

    // 成功反馈动画
    row.updating = false;
    row.updateSuccess = true;
    setTimeout(() => {
      row.updateSuccess = false;
    }, 2000);
  } catch (error) {
    row.updating = false;
    ElMessage.error("保存失败");
  }
};

// 处理开关切换
const handleTableSwitchChange = async (val) => {
  if (!currentTable.value) return;

  switchLoading.value = true;
  try {
    await metadataApi.updateTable(currentTable.value.id, {
      is_active_for_ai: val,
    });
    ElMessage.success(val ? "已加入 AI 上下文" : "已从 AI 上下文中移除");
  } catch (error) {
    // 失败回滚
    currentTable.value.is_active_for_ai = !val;
    ElMessage.error("设置失败");
  } finally {
    switchLoading.value = false;
  }
};
</script>

<style scoped>
/* 定义滚动条样式，使其更优雅 */
:deep(.el-scrollbar__bar.is-vertical) {
  width: 4px;
}
:deep(.el-input__wrapper) {
  box-shadow: none !important;
  border: 1px solid #e5e7eb; /* tailwind gray-200 */
  transition: all 0.2s;
}
:deep(.el-input__wrapper.is-focus) {
  border-color: #009688 !important; /* Teal-500 */
  box-shadow: 0 0 0 1px #009688 !important;
}
</style>
