<template>
  <div class="user-container">
    <el-card>
      <template #header>
        <div class="card-header">
          <span>👥 用户管理</span>
          <el-button
            type="primary"
            @click="handleAdd"
            v-permission="'sys:user:add'"
          >
            + 新建用户
          </el-button>
        </div>
      </template>

      <el-table
        :data="tableData"
        v-loading="loading"
        border
        style="width: 100%"
      >
        <el-table-column prop="id" label="ID" width="80" />
        <el-table-column prop="username" label="用户名" />

        <el-table-column label="角色">
          <template #default="scope">
            <el-tag
              v-for="role in scope.row.roles"
              :key="role.id"
              size="small"
              style="margin-right: 5px"
              :type="role.slug === 'admin' ? 'danger' : 'info'"
            >
              {{ role.name }}
            </el-tag>
          </template>
        </el-table-column>

        <el-table-column prop="created_at" label="创建时间">
          <template #default="scope">
            {{ new Date(scope.row.created_at).toLocaleString() }}
          </template>
        </el-table-column>

        <el-table-column label="状态" width="100" align="center">
          <template #default="scope">
            <el-switch
              v-model="scope.row.is_active"
              :active-value="true"
              :inactive-value="false"
              @change="handleStatusChange(scope.row)"
              :disabled="scope.row.username === 'admin'"
            />
          </template>
        </el-table-column>

        <el-table-column label="操作" width="200">
          <template #default="scope">
            <el-button
              link
              type="primary"
              size="small"
              @click="handleEdit(scope.row)"
              v-permission="'sys:user:edit'"
            >
              编辑
            </el-button>
            <el-button
              link
              type="danger"
              size="small"
              @click="handleDelete(scope.row)"
              v-permission="'sys:user:delete'"
            >
              删除
            </el-button>
          </template>
        </el-table-column>
      </el-table>
    </el-card>

    <el-dialog v-model="dialogVisible" :title="dialogTitle" width="500px">
      <el-form
        :model="formData"
        :rules="rules"
        ref="formRef"
        label-width="80px"
      >
        <el-form-item label="用户名" prop="username">
          <el-input v-model="formData.username" placeholder="请输入用户名" />
        </el-form-item>

        <el-form-item label="密码" prop="password">
          <el-input
            v-model="formData.password"
            type="password"
            show-password
            :placeholder="isEdit ? '留空则不修改密码' : '请输入密码'"
          />
        </el-form-item>

        <el-form-item label="角色" prop="role_ids">
          <el-select
            v-model="formData.role_ids"
            multiple
            placeholder="请选择角色"
            style="width: 100%"
          >
            <el-option
              v-for="item in roleOptions"
              :key="item.id"
              :label="item.name"
              :value="item.id"
            />
          </el-select>
        </el-form-item>
      </el-form>

      <template #footer>
        <div class="dialog-footer">
          <el-button @click="dialogVisible = false">取消</el-button>
          <el-button type="primary" @click="handleSubmit">确定</el-button>
        </div>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted, nextTick } from "vue";
import {
  getUserList,
  createUser,
  updateUser,
  deleteUser,
} from "../../api/user";
import { getRoleList } from "../../api/role";
import { ElMessage, ElMessageBox } from "element-plus";

// --- 1. 基础数据 ---
const tableData = ref([]); // 用户列表
const roleOptions = ref([]); // 角色列表 (用于下拉框选择)
const loading = ref(false); // 表格加载状态

// --- 2. 弹窗与表单数据 ---
const dialogVisible = ref(false); // 弹窗是否显示
const dialogTitle = ref(""); // 弹窗标题 (新增/编辑)
const isEdit = ref(false); // 当前是否是编辑模式
const formRef = ref(null); // 表单组件引用 (用于触发验证)

// 表单数据模型
const formData = reactive({
  id: undefined,
  username: "",
  password: "",
  role_ids: [], // 选中的角色ID数组
});

// 表单验证规则
const rules = {
  username: [
    { required: true, message: "请输入用户名", trigger: "blur" },
    { min: 3, message: "长度至少3位", trigger: "blur" },
  ],
  password: [
    // 只有在新增模式下，密码才是必填的
    {
      required: !isEdit.value,
      validator: (rule, value, callback) => {
        if (!isEdit.value && !value) {
          callback(new Error("请输入密码"));
        } else if (value && value.length < 6) {
          callback(new Error("密码长度至少6位"));
        } else {
          callback();
        }
      },
      trigger: "blur",
    },
  ],
  role_ids: [
    { required: true, message: "请至少选择一个角色", trigger: "change" },
  ],
};

// --- 3. 获取数据逻辑 ---

// 获取用户列表
const fetchData = async () => {
  loading.value = true;
  try {
    tableData.value = await getUserList();
  } catch (error) {
    console.error(error);
  } finally {
    loading.value = false;
  }
};

// 获取角色列表 (用于弹窗里的下拉框)
const fetchRoles = async () => {
  try {
    roleOptions.value = await getRoleList();
  } catch (error) {
    console.error(error);
  }
};

// --- 4. 交互逻辑 (增删改) ---

// 打开“新增”弹窗
const handleAdd = () => {
  isEdit.value = false;
  dialogTitle.value = "新增用户";
  dialogVisible.value = true;

  // 重置表单
  formData.id = undefined;
  formData.username = "";
  formData.password = "";
  formData.role_ids = [];

  // 清除验证报错
  nextTick(() => {
    formRef.value?.clearValidate();
  });
};

// 打开“编辑”弹窗
const handleEdit = (row) => {
  isEdit.value = true;
  dialogTitle.value = "编辑用户";
  dialogVisible.value = true;

  // 回填数据
  formData.id = row.id;
  formData.username = row.username;
  formData.password = ""; // 编辑时不回显密码，留空表示不修改
  // 提取当前用户已有的角色ID
  formData.role_ids = row.roles.map((r) => r.id);

  nextTick(() => {
    formRef.value?.clearValidate();
  });
};

// 提交表单 (新增或保存)
const handleSubmit = async () => {
  // 1. 先进行表单验证
  await formRef.value.validate(async (valid) => {
    if (valid) {
      try {
        if (isEdit.value) {
          // 编辑模式
          await updateUser(formData.id, formData);
          ElMessage.success("更新成功");
        } else {
          // 新增模式
          await createUser(formData);
          ElMessage.success("创建成功");
        }
        dialogVisible.value = false; // 关闭弹窗
        fetchData(); // 刷新列表
      } catch (error) {
        console.error(error);
      }
    }
  });
};

// 删除用户
const handleDelete = (row) => {
  ElMessageBox.confirm(`确定要删除用户 "${row.username}" 吗？`, "警告", {
    confirmButtonText: "确定",
    cancelButtonText: "取消",
    type: "warning",
  }).then(async () => {
    await deleteUser(row.id);
    ElMessage.success("删除成功");
    fetchData();
  });
};

// 处理状态变更
const handleStatusChange = async (row) => {
  try {
    await updateUser(row.id, { is_active: row.is_active });
    ElMessage.success(row.is_active ? "账号已启用" : "账号已冻结");
  } catch (error) {
    // 如果失败，把开关拨回去
    row.is_active = !row.is_active;
  }
};

// 页面加载时执行
onMounted(() => {
  fetchData();
  fetchRoles(); // 提前把角色列表拉下来备用
});
</script>

<style scoped>
.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}
</style>
