<template>
  <div
    class="h-[calc(100vh-100px)] flex gap-4 p-4 overflow-hidden bg-[#f4f7fe] dark:bg-[#09090b]"
  >
    <div
      class="w-72 flex flex-col bg-white dark:bg-[#111827] rounded-xl shadow-sm border border-gray-100 dark:border-white/10 overflow-hidden transition-all duration-300"
    >
      <div
        class="p-4 border-b border-gray-100 dark:border-white/10 bg-white dark:bg-[#111827] sticky top-0 z-10 space-y-3"
      >
        <div class="flex items-center gap-2">
          <el-select
            v-model="activeDataSourceId"
            placeholder="选择数据源"
            size="default"
            class="flex-1"
            @change="handleSourceChange"
          >
            <template #prefix
              ><el-icon><DataBoard /></el-icon
            ></template>
            <el-option
              v-for="item in dataSourceList"
              :key="item.id"
              :label="item.name"
              :value="item.id"
            />
          </el-select>

          <el-tooltip content="连接新数据库" placement="top">
            <el-button
              type="primary"
              size="default"
              circle
              plain
              @click="openSyncDialog"
            >
              <el-icon><Plus /></el-icon>
            </el-button>
          </el-tooltip>
        </div>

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
              <span class="truncate" :title="table.name">{{ table.name }}</span>
            </div>
            <span
              v-if="table.business_name"
              class="text-xs px-1.5 py-0.5 rounded bg-gray-100 dark:bg-gray-700 text-gray-500 scale-90"
            >
              {{ table.business_name }}
            </span>
          </li>
        </ul>

        <div
          v-if="filteredTables.length === 0 && !loading"
          class="p-4 text-center text-gray-400 text-xs"
        >
          暂无数据表，请先同步
        </div>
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
                <el-icon><InfoFilled /></el-icon>
                {{ currentTable.original_comment || "暂无数据库原始注释" }}
              </span>
            </p>
          </div>

          <div class="flex items-center gap-4">
            <div
              class="flex items-center gap-2 bg-white dark:bg-gray-800 px-3 py-1.5 rounded-full border border-gray-200 dark:border-gray-700 shadow-sm transition-colors hover:border-teal-200"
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
              AI 自动补全
            </el-button>
          </div>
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

          <el-table-column label="业务含义 (Prompt)" min-width="250">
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
        <p v-if="!activeDataSourceId">请先在左上角选择或连接一个数据源</p>
        <p v-else>请在左侧选择一张数据表</p>
      </div>
    </div>

    <el-dialog
      v-model="showSyncDialog"
      title="连接/同步数据库"
      width="500px"
      align-center
    >
      <el-form :model="syncForm" label-width="100px" size="large" class="mt-4">
        <el-form-item label="数据源名称">
          <el-input
            v-model="syncForm.source_name"
            placeholder="给连接起个名，如：测试库"
          />
        </el-form-item>

        <el-divider content-position="left">连接配置</el-divider>

        <el-form-item label="类型">
          <el-select v-model="syncForm.connection.db_type" class="w-full">
            <el-option label="MySQL" value="mysql" />
            <el-option label="PostgreSQL" value="postgresql" />
          </el-select>
        </el-form-item>

        <el-row :gutter="12">
          <el-col :span="16">
            <el-form-item label="Host">
              <el-input
                v-model="syncForm.connection.host"
                placeholder="127.0.0.1"
              />
            </el-form-item>
          </el-col>
          <el-col :span="8">
            <el-form-item label="Port" label-width="40px">
              <el-input
                v-model.number="syncForm.connection.port"
                placeholder="3306"
              />
            </el-form-item>
          </el-col>
        </el-row>

        <el-form-item label="User">
          <el-input v-model="syncForm.connection.user" placeholder="root" />
        </el-form-item>

        <el-form-item label="Password">
          <el-input
            v-model="syncForm.connection.password"
            type="password"
            show-password
            placeholder="数据库密码"
          />
        </el-form-item>

        <el-form-item label="DB Name">
          <el-input
            v-model="syncForm.connection.db_name"
            placeholder="数据库名称"
          />
        </el-form-item>
      </el-form>

      <template #footer>
        <span class="dialog-footer">
          <el-button @click="showSyncDialog = false">取消</el-button>
          <el-button
            type="primary"
            :loading="syncing"
            color="#009688"
            @click="handleSync"
          >
            开始扫描并同步
          </el-button>
        </span>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from "vue";

import { ElMessage } from "element-plus";
import { metadataApi } from "../../api/metadata";

// --- 状态定义 ---
const loading = ref(false);
const switchLoading = ref(false);
const searchQuery = ref("");
const activeTableId = ref(null);
const dataSource = ref({ tables: [] });

// 数据源列表状态
const activeDataSourceId = ref(null);
const dataSourceList = ref([]);

// 同步弹窗状态
const showSyncDialog = ref(false);
const syncing = ref(false);
const syncForm = ref({
  source_name: "新数据源",
  connection: {
    db_type: "mysql",
    host: "127.0.0.1",
    port: 3306,
    user: "ai_reader",
    password: "123456",
    db_name: "his_test",
  },
});

// --- 初始化 ---
onMounted(async () => {
  await loadDataSourceList();
});

// --- 核心方法 ---

// 1. 加载所有数据源列表
const loadDataSourceList = async () => {
  try {
    const list = await metadataApi.getDataSources();
    dataSourceList.value = list;

    // 智能默认选中：如果没有选中，且列表不为空，选中最新的一个
    if (list.length > 0 && !activeDataSourceId.value) {
      // 假设 ID 越大越新，排序取第一个
      const latest = list.sort((a, b) => b.id - a.id)[0];
      activeDataSourceId.value = latest.id;
      await fetchDataSource(latest.id);
    }
  } catch (error) {
    console.error("加载数据源列表失败", error);
    ElMessage.error("无法加载数据源列表");
  }
};

// 2. 切换数据源下拉框
const handleSourceChange = async (val) => {
  if (val) {
    activeTableId.value = null; // 切换源后清空选中的表
    await fetchDataSource(val);
  }
};

// 3. 获取特定数据源的详细表结构
const fetchDataSource = async (id) => {
  loading.value = true;
  dataSource.value = { tables: [] }; // 先清空，避免闪烁
  try {
    const res = await metadataApi.getDataSource(id);
    dataSource.value = res;
    // 默认选中第一张表
    if (res.tables.length > 0) {
      activeTableId.value = res.tables[0].id;
    }
  } catch (error) {
    console.error(error);
    ElMessage.error("加载表结构失败");
  } finally {
    loading.value = false;
  }
};

// 4. 打开同步弹窗
const openSyncDialog = () => {
  // 重置表单，方便输入
  syncForm.value.source_name = "新数据源";
  syncForm.value.connection.password = "";
  showSyncDialog.value = true;
};

// 5. 执行同步 (Sync)
const handleSync = async () => {
  if (!syncForm.value.connection.password) {
    ElMessage.warning("请输入数据库密码");
    return;
  }

  syncing.value = true;
  try {
    const res = await metadataApi.syncDataSource(syncForm.value);
    ElMessage.success(`同步成功！共发现 ${res.table_count} 张表`);
    showSyncDialog.value = false;

    // 同步成功后：刷新列表，并自动选中这个新源
    await loadDataSourceList();
    activeDataSourceId.value = res.source_id;
    await fetchDataSource(res.source_id);
  } catch (error) {
    console.error(error);
    ElMessage.error("同步失败，请检查连接配置");
  } finally {
    syncing.value = false;
  }
};

// 6. 更新字段注释 (Auto Save)
const handleUpdate = async (row) => {
  // 简单优化：如果没有修改，其实可以不发请求（这里省略对比逻辑）
  row.updating = true;
  row.updateSuccess = false;

  try {
    await metadataApi.updateColumn(row.id, {
      comment: row.comment,
      sample_values: row.sample_values,
    });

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

// 7. 切换 AI 白名单开关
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

// --- 计算属性 ---

// 左侧列表搜索过滤
const filteredTables = computed(() => {
  const tables = dataSource.value.tables || [];
  if (!searchQuery.value) return tables;

  const q = searchQuery.value.toLowerCase();
  return tables.filter(
    (t) =>
      t.name.toLowerCase().includes(q) ||
      (t.business_name && t.business_name.toLowerCase().includes(q))
  );
});

// 当前选中的表对象
const currentTable = computed(() => {
  const tables = dataSource.value.tables || [];
  return tables.find((t) => t.id === activeTableId.value) || null;
});
</script>

<style scoped>
:deep(.el-scrollbar__bar.is-vertical) {
  width: 4px;
}
:deep(.el-input__wrapper) {
  box-shadow: none !important;
  border: 1px solid #e5e7eb;
  transition: all 0.2s;
}
:deep(.el-input__wrapper.is-focus) {
  border-color: #009688 !important;
  box-shadow: 0 0 0 1px #009688 !important;
}
</style>
