<template>
  <div class="log-container">
    <el-card>
      <template #header>
        <div class="card-header">
          <span>📜 操作日志</span>
          <el-button type="primary" @click="fetchData">刷新</el-button>
        </div>
      </template>

      <el-table
        :data="tableData"
        v-loading="loading"
        border
        style="width: 100%"
        height="calc(100vh - 200px)"
      >
        <el-table-column prop="id" label="ID" width="70" />

        <el-table-column prop="username" label="操作人" width="120">
          <template #default="scope">
            <el-tag v-if="scope.row.username === 'Anonymous'" type="info"
              >匿名</el-tag
            >
            <span v-else>{{ scope.row.username }}</span>
          </template>
        </el-table-column>

        <el-table-column prop="description" label="行为描述" width="180">
          <template #default="scope">
            <span style="font-weight: bold">{{
              scope.row.description || "常规请求"
            }}</span>
          </template>
        </el-table-column>

        <el-table-column prop="method" label="方法" width="80" align="center">
          <template #default="scope">
            <el-tag :type="getMethodColor(scope.row.method)">{{
              scope.row.method
            }}</el-tag>
          </template>
        </el-table-column>

        <el-table-column
          prop="path"
          label="请求路径"
          min-width="200"
          show-overflow-tooltip
        />

        <el-table-column prop="ip_address" label="IP地址" width="130" />

        <el-table-column
          prop="status_code"
          label="状态"
          width="80"
          align="center"
        >
          <template #default="scope">
            <el-tag
              :type="scope.row.status_code === 200 ? 'success' : 'danger'"
            >
              {{ scope.row.status_code }}
            </el-tag>
          </template>
        </el-table-column>

        <el-table-column prop="process_time" label="耗时" width="100">
          <template #default="scope">
            <span
              :style="{
                color: scope.row.process_time > 1000 ? 'red' : 'inherit',
              }"
            >
              {{ scope.row.process_time?.toFixed(2) }} ms
            </span>
          </template>
        </el-table-column>

        <el-table-column prop="created_at" label="操作时间" width="180">
          <template #default="scope">
            {{ new Date(scope.row.created_at).toLocaleString() }}
          </template>
        </el-table-column>
      </el-table>
    </el-card>
  </div>
</template>

<script setup>
import { ref, onMounted } from "vue";
import { getLogList } from "../../api/log";

const tableData = ref([]);
const loading = ref(false);

const fetchData = async () => {
  loading.value = true;
  try {
    // 默认只查前50条，实际项目可以加分页组件
    tableData.value = await getLogList({ limit: 50 });
  } finally {
    loading.value = false;
  }
};

// 辅助函数：根据 Method 返回颜色
const getMethodColor = (method) => {
  switch (method) {
    case "GET":
      return "primary";
    case "POST":
      return "success";
    case "PUT":
      return "warning";
    case "DELETE":
      return "danger";
    default:
      return "info";
  }
};

onMounted(() => {
  fetchData();
});
</script>

<style scoped>
.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}
</style>
