<template>
  <div class="app-container p-4">
    <el-card shadow="never">
      <template #header>
        <div class="font-bold">系统参数配置</div>
      </template>

      <el-tabs v-model="activeTab" @tab-click="handleTabClick">
        <el-tab-pane label="🤖 AI 模型设置" name="llm_setting">
          <el-form :model="llmForm" label-width="120px" class="max-w-2xl mt-4">
            <el-form-item label="模型提供商">
              <el-select v-model="llmForm.provider" placeholder="选择提供商">
                <el-option label="OpenAI" value="openai" />
                <el-option label="DeepSeek" value="deepseek" />
                <el-option label="Local (Ollama)" value="ollama" />
              </el-select>
            </el-form-item>

            <el-form-item label="Base URL">
              <el-input
                v-model="llmForm.base_url"
                placeholder="例如: https://api.openai.com/v1"
              />
            </el-form-item>

            <el-form-item label="API Key">
              <el-input
                v-model="llmForm.api_key"
                type="password"
                show-password
                placeholder="sk-xxxxxxxx"
              />
            </el-form-item>

            <el-form-item label="模型名称">
              <el-input
                v-model="llmForm.model_name"
                placeholder="例如: gpt-3.5-turbo 或 deepseek-coder"
              />
            </el-form-item>

            <el-form-item>
              <el-button
                type="primary"
                :loading="loading"
                @click="handleSave('llm_setting')"
              >
                保存 AI 配置
              </el-button>
            </el-form-item>
          </el-form>
        </el-tab-pane>

        <el-tab-pane label="🏥 医院数据库 (HIS)" name="his_db">
          <el-alert
            title="注意：此处配置 AI 读取数据的目标数据库（只读权限推荐）"
            type="info"
            show-icon
            :closable="false"
            class="mb-4"
          />

          <el-form :model="dbForm" label-width="120px" class="max-w-2xl">
            <el-form-item label="数据库类型">
              <el-select v-model="dbForm.db_type">
                <el-option label="MySQL" value="mysql" />
                <el-option label="Oracle" value="oracle" />
                <el-option label="PostgreSQL" value="postgresql" />
              </el-select>
            </el-form-item>

            <el-form-item label="主机地址 (Host)">
              <el-input v-model="dbForm.db_host" placeholder="192.168.x.x" />
            </el-form-item>

            <el-form-item label="端口 (Port)">
              <el-input v-model="dbForm.db_port" placeholder="3306 或 1521" />
            </el-form-item>

            <el-form-item label="数据库/SID">
              <el-input
                v-model="dbForm.service_name"
                placeholder="MySQL库名 或 Oracle SID/ServiceName"
              />
            </el-form-item>

            <el-form-item label="用户名">
              <el-input v-model="dbForm.db_user" />
            </el-form-item>

            <el-form-item label="密码">
              <el-input
                v-model="dbForm.db_password"
                type="password"
                show-password
              />
            </el-form-item>

            <el-form-item>
              <el-button
                type="primary"
                :loading="loading"
                @click="handleSave('his_db')"
              >
                保存配置
              </el-button>

              <el-button
                type="success"
                :loading="testLoading"
                @click="handleTestConnection"
              >
                测试连接
              </el-button>
            </el-form-item>
          </el-form>
        </el-tab-pane>
      </el-tabs>
    </el-card>
  </div>
</template>

<script setup>
import { ref, onMounted, reactive } from "vue";
import { ElMessage } from "element-plus";
import {
  getConfigList,
  saveConfig,
  testDbConnection,
} from "../../../api/system/config";

const activeTab = ref("llm_setting");
const loading = ref(false);
const testLoading = ref(false);

// 定义表单数据模型
const llmForm = reactive({
  provider: "openai",
  base_url: "",
  api_key: "",
  model_name: "",
});

const dbForm = reactive({
  db_type: "mysql",
  db_host: "",
  db_port: "",
  service_name: "",
  db_user: "",
  db_password: "",
});

// 加载数据函数
const loadData = async (group) => {
  loading.value = true;
  try {
    const res = await getConfigList(group);
    const data = res.data; // 假设后端返回结构是 { code: 200, data: {...} }

    // 简单的对象合并，把后端数据填入表单
    if (group === "llm_setting") {
      Object.assign(llmForm, data);
    } else if (group === "his_db") {
      Object.assign(dbForm, data);
    }
  } catch (error) {
    console.error(error);
  } finally {
    loading.value = false;
  }
};

// 切换 Tab 时重新加载对应数据
const handleTabClick = (tab) => {
  loadData(tab.props.name);
};

// 保存逻辑
const handleSave = async (group) => {
  loading.value = true;
  try {
    // 1. 准备数据
    const targetForm = group === "llm_setting" ? llmForm : dbForm;
    // 转换为后端需要的 items 数组结构
    const items = Object.keys(targetForm).map((key) => ({
      key: key,
      value: targetForm[key],
      // 简单判断：key里包含 key 或 password 的标记为敏感
      is_sensitive: key.includes("key") || key.includes("password"),
    }));

    // 2. 发送请求
    await saveConfig({
      group: group,
      items: items,
    });

    ElMessage.success("配置保存成功");
  } catch (error) {
    ElMessage.error("保存失败");
  } finally {
    loading.value = false;
  }
};

// 测试连接逻辑
const handleTestConnection = async () => {
  testLoading.value = true;
  try {
    // 直接把表单数据发给后端测试
    const res = await testDbConnection(dbForm);
    if (res.data === true) {
      ElMessage.success("连接成功！数据库通信正常");
    } else {
      ElMessage.warning("连接测试未通过，请检查参数");
    }
  } catch (error) {
    // 错误信息通常在 response.data.message 中
    ElMessage.error("连接失败，请检查网络或账号密码");
  } finally {
    testLoading.value = false;
  }
};

// 页面加载时初始化
onMounted(() => {
  loadData("llm_setting");
});
</script>
