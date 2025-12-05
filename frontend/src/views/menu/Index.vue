<template>
  <div class="menu-container">
    <el-card>
      <template #header>
        <div class="card-header">
          <span>📂 菜单管理</span>
          <div>
            <el-button type="success" @click="openBatchDialog">
              ✨ 一键生成模块
            </el-button>
            <el-button type="primary" @click="handleAdd(0)">
              + 新增顶级菜单
            </el-button>
          </div>
        </div>
      </template>

      <el-table
        :data="tableData"
        style="width: 100%; margin-bottom: 20px"
        row-key="id"
        border
        default-expand-all
        :tree-props="{ children: 'children', hasChildren: 'hasChildren' }"
        v-loading="loading"
      >
        <el-table-column prop="name" label="名称" width="200" />

        <el-table-column prop="icon" label="图标" width="80" align="center">
          <template #default="scope">
            <el-icon v-if="scope.row.icon">
              <component :is="scope.row.icon" />
            </el-icon>
          </template>
        </el-table-column>

        <el-table-column prop="type" label="类型" width="100" align="center">
          <template #default="scope">
            <el-tag v-if="scope.row.type === 'menu'" type="success"
              >菜单</el-tag
            >
            <el-tag v-else type="warning">按钮</el-tag>
          </template>
        </el-table-column>

        <el-table-column prop="code" label="权限标识 (Code)" />
        <el-table-column prop="path" label="路由路径" />

        <el-table-column label="操作" width="220">
          <template #default="scope">
            <el-button
              link
              type="primary"
              size="small"
              @click="handleEdit(scope.row)"
            >
              编辑
            </el-button>
            <el-button
              link
              type="primary"
              size="small"
              @click="handleAdd(scope.row.id)"
            >
              新增下级
            </el-button>
            <el-button
              link
              type="danger"
              size="small"
              @click="handleDelete(scope.row)"
            >
              删除
            </el-button>
          </template>
        </el-table-column>
      </el-table>
    </el-card>

    <el-dialog v-model="dialogVisible" :title="dialogTitle" width="600px">
      <el-form
        :model="formData"
        :rules="rules"
        ref="formRef"
        label-width="100px"
      >
        <el-form-item label="上级菜单">
          <el-tree-select
            v-model="formData.parent_id"
            :data="treeSelectData"
            :props="{ label: 'name', value: 'id', children: 'children' }"
            placeholder="选择上级菜单 (留空则为顶级)"
            check-strictly
            style="width: 100%"
          />
        </el-form-item>

        <el-form-item label="类型" prop="type">
          <el-radio-group v-model="formData.type">
            <el-radio value="menu">菜单</el-radio>
            <el-radio value="button">按钮</el-radio>
          </el-radio-group>
        </el-form-item>

        <el-form-item label="名称" prop="name">
          <el-input v-model="formData.name" placeholder="如：系统设置" />
        </el-form-item>

        <el-form-item label="权限标识" prop="code">
          <el-input v-model="formData.code" placeholder="如：sys:config:list" />
        </el-form-item>

        <template v-if="formData.type === 'menu'">
          <el-form-item label="路由路径">
            <el-input v-model="formData.path" placeholder="如：/settings" />
          </el-form-item>
          <el-form-item label="图标">
            <el-input
              v-model="formData.icon"
              placeholder="Element Plus 图标名"
            />
          </el-form-item>
        </template>
      </el-form>
      <template #footer>
        <el-button @click="dialogVisible = false">取消</el-button>
        <el-button type="primary" @click="handleSubmit">确定</el-button>
      </template>
    </el-dialog>

    <el-dialog
      v-model="batchDialogVisible"
      title="🚀 高级模块生成器"
      width="550px"
    >
      <el-form :model="batchData" label-width="100px">
        <el-form-item label="挂载位置">
          <el-tree-select
            v-model="batchData.parent_id"
            :data="treeSelectData"
            :props="{ label: 'name', value: 'id', children: 'children' }"
            placeholder="默认作为顶级菜单"
            check-strictly
            style="width: 100%"
          />
        </el-form-item>

        <el-form-item label="模块名称">
          <el-input v-model="batchData.name" placeholder="例如：登录日志" />
        </el-form-item>

        <el-form-item label="模块标识">
          <el-input
            v-model="batchData.code"
            placeholder="例如：login_log (英文)"
          />
        </el-form-item>

        <el-form-item label="图标">
          <el-input v-model="batchData.icon" placeholder="例如：List" />
        </el-form-item>

        <el-form-item label="生成按钮">
          <el-checkbox-group v-model="batchData.buttons">
            <el-checkbox value="add">新增 (add)</el-checkbox>
            <el-checkbox value="delete">删除 (delete)</el-checkbox>
            <el-checkbox value="edit">编辑 (edit)</el-checkbox>
            <el-checkbox value="list">查看 (list)</el-checkbox>
            <el-checkbox value="export">导出 (export)</el-checkbox>
            <el-checkbox value="import">导入 (import)</el-checkbox>
          </el-checkbox-group>
        </el-form-item>

        <el-form-item label="预览结构">
          <div
            style="
              font-size: 12px;
              color: #666;
              background: #f4f4f5;
              padding: 10px;
              border-radius: 4px;
              line-height: 1.6;
              width: 100%;
            "
          >
            <div>
              📂 {{ batchData.name || "模块名" }}
              <span style="color: #909399"
                >(sys:{{ batchData.code || "code" }})</span
              >
            </div>
            <div
              v-for="btn in batchData.buttons"
              :key="btn"
              style="padding-left: 20px"
            >
              └─ 🔘 {{ btnNameMap[btn] }}
              <span style="color: #909399"
                >(sys:{{ batchData.code || "code" }}:{{ btn }})</span
              >
            </div>
          </div>
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="batchDialogVisible = false">取消</el-button>
        <el-button
          type="success"
          :loading="batchLoading"
          @click="handleBatchSubmit"
          >🚀 立即生成</el-button
        >
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted, nextTick, computed } from "vue";
import {
  getAllMenus,
  createMenu,
  updateMenu,
  deleteMenu,
} from "../../api/menu";
import { ElMessage, ElMessageBox } from "element-plus";

// --- 基础数据 ---
const tableData = ref([]);
const loading = ref(false);
const rawMenuList = ref([]); // 原始扁平数据

// --- 普通弹窗数据 ---
const dialogVisible = ref(false);
const dialogTitle = ref("");
const isEdit = ref(false);
const formRef = ref(null);

const formData = reactive({
  id: undefined,
  parent_id: 0,
  name: "",
  code: "",
  type: "menu",
  path: "",
  icon: "",
});

const rules = {
  name: [{ required: true, message: "请输入名称", trigger: "blur" }],
  code: [{ required: true, message: "请输入权限标识", trigger: "blur" }],
  type: [{ required: true, message: "请选择类型", trigger: "change" }],
};

// --- 批量生成弹窗数据 ---
const batchDialogVisible = ref(false);
const batchLoading = ref(false);
const batchData = reactive({
  parent_id: 0, // 挂载点
  name: "",
  code: "",
  icon: "Menu",
  buttons: ["add", "delete", "edit", "list"], // 默认选中的按钮
});

// 按钮标识与中文名的映射
const btnNameMap = {
  add: "新增",
  delete: "删除",
  edit: "编辑",
  list: "查看列表",
  export: "导出",
  import: "导入",
};

// --- 计算属性 ---
const treeSelectData = computed(() => {
  const root = { id: 0, name: "顶级菜单", children: [] };
  return [root, ...tableData.value];
});

// --- 工具：列表转树 ---
const listToTree = (list) => {
  const map = {};
  const tree = [];
  const newList = JSON.parse(JSON.stringify(list));

  newList.forEach((item) => {
    map[item.id] = { ...item, children: [] };
  });

  newList.forEach((item) => {
    const node = map[item.id];
    if (item.parent_id === 0) {
      tree.push(node);
    } else {
      if (map[item.parent_id]) {
        map[item.parent_id].children.push(node);
      }
    }
  });
  return tree;
};

// --- API 调用 ---
const fetchData = async () => {
  loading.value = true;
  const res = await getAllMenus();
  rawMenuList.value = res;
  tableData.value = listToTree(res);
  loading.value = false;
};

// --- 普通交互逻辑 ---
const handleAdd = (parentId = 0) => {
  isEdit.value = false;
  dialogTitle.value = "新增菜单/权限";
  dialogVisible.value = true;

  formData.id = undefined;
  formData.parent_id = parentId;
  formData.name = "";
  formData.code = "";
  formData.type = "menu";
  formData.path = "";
  formData.icon = "";

  nextTick(() => formRef.value?.clearValidate());
};

const handleEdit = (row) => {
  isEdit.value = true;
  dialogTitle.value = "编辑菜单";
  dialogVisible.value = true;

  formData.id = row.id;
  formData.parent_id = row.parent_id;
  formData.name = row.name;
  formData.code = row.code;
  formData.type = row.type;
  formData.path = row.path;
  formData.icon = row.icon;

  nextTick(() => formRef.value?.clearValidate());
};

const handleSubmit = async () => {
  await formRef.value.validate(async (valid) => {
    if (valid) {
      if (isEdit.value) {
        await updateMenu(formData.id, formData);
        ElMessage.success("更新成功");
      } else {
        await createMenu(formData);
        ElMessage.success("创建成功");
      }
      dialogVisible.value = false;
      fetchData();
    }
  });
};

const handleDelete = (row) => {
  ElMessageBox.confirm(`确定删除 "${row.name}" 吗？`, "警告", {
    type: "warning",
  })
    .then(async () => {
      await deleteMenu(row.id);
      ElMessage.success("删除成功");
      fetchData();
    })
    .catch((err) => {
      if (err.response) {
        ElMessage.error(err.response.data.detail || "删除失败");
      }
    });
};

// --- 批量生成交互逻辑 ---
const openBatchDialog = () => {
  batchData.parent_id = 0;
  batchData.name = "";
  batchData.code = "";
  batchData.icon = "Menu";
  batchData.buttons = ["add", "delete", "edit", "list"];
  batchDialogVisible.value = true;
};

const handleBatchSubmit = async () => {
  if (!batchData.name || !batchData.code) {
    ElMessage.warning("请填写模块名称和标识");
    return;
  }

  batchLoading.value = true;
  try {
    // 1. 创建菜单 (使用用户选择的 parent_id 挂载)
    const menuRes = await createMenu({
      name: batchData.name,
      code: `sys:${batchData.code}`,
      type: "menu",
      path: `/${batchData.code}s`,
      icon: batchData.icon,
      parent_id: batchData.parent_id,
    });

    // 2. 根据勾选情况，并发创建按钮
    const parentId = menuRes.id;

    // 构造请求任务
    const promises = batchData.buttons.map((btnKey) => {
      return createMenu({
        name: `${btnNameMap[btnKey]}${batchData.name}`, // 如：导出登录日志
        code: `sys:${batchData.code}:${btnKey}`, // 如：sys:login_log:export
        type: "button",
        parent_id: parentId,
      });
    });

    await Promise.all(promises);

    ElMessage.success(
      `🎉 成功生成模块 [${batchData.name}] 及 [${batchData.buttons.length}] 个权限！`
    );
    batchDialogVisible.value = false;
    fetchData(); // 刷新列表
  } catch (error) {
    console.error(error);
  } finally {
    batchLoading.value = false;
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
