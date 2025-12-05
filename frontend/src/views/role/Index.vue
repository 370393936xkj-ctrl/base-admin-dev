<template>
  <div class="role-container">
    <el-card>
      <template #header>
        <div class="card-header">
          <span>🎭 角色管理</span>
          <el-button
            type="primary"
            @click="handleAdd"
            v-permission="'sys:role:add'"
          >
            + 新建角色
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
        <el-table-column prop="name" label="角色名称" />
        <el-table-column prop="slug" label="标识 (Slug)">
          <template #default="scope">
            <el-tag type="info">{{ scope.row.slug }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="description" label="描述" />
        <el-table-column label="操作" width="200">
          <template #default="scope">
            <el-button
              link
              type="primary"
              size="small"
              @click="handleEdit(scope.row)"
              v-permission="'sys:role:edit'"
            >
              权限/编辑
            </el-button>
            <el-button
              link
              type="danger"
              size="small"
              @click="handleDelete(scope.row)"
              :disabled="scope.row.slug === 'admin'"
              v-permission="'sys:role:delete'"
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
        label-width="80px"
      >
        <el-form-item label="名称" prop="name">
          <el-input v-model="formData.name" placeholder="如：财务专员" />
        </el-form-item>
        <el-form-item label="标识" prop="slug">
          <el-input
            v-model="formData.slug"
            placeholder="如：finance (唯一标识)"
            :disabled="isEdit"
          />
        </el-form-item>
        <el-form-item label="描述" prop="description">
          <el-input v-model="formData.description" type="textarea" />
        </el-form-item>

        <el-form-item label="权限分配">
          <div class="tree-border">
            <el-tree
              ref="treeRef"
              :data="menuTreeData"
              show-checkbox
              node-key="id"
              :props="{ label: 'name', children: 'children' }"
              default-expand-all
            />
          </div>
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
  getRoleList,
  createRole,
  updateRole,
  deleteRole,
  getRoleMenus,
} from "../../api/role";
import { getAllMenus } from "../../api/menu";
import { ElMessage, ElMessageBox } from "element-plus";

// --- 基础数据 ---
const tableData = ref([]);
const loading = ref(false);
const menuTreeData = ref([]); // 完整的菜单树数据

// --- 弹窗数据 ---
const dialogVisible = ref(false);
const dialogTitle = ref("");
const isEdit = ref(false);
const formRef = ref(null);
const treeRef = ref(null); // 树形控件的引用

const formData = reactive({
  id: undefined,
  name: "",
  slug: "",
  description: "",
  menu_ids: [],
});

const rules = {
  name: [{ required: true, message: "请输入角色名称", trigger: "blur" }],
  slug: [{ required: true, message: "请输入唯一标识", trigger: "blur" }],
};

// --- 工具函数：将平铺列表转为树形结构 ---
const listToTree = (list) => {
  const map = {};
  const tree = [];

  // 1. 初始化 Map
  list.forEach((item) => {
    map[item.id] = { ...item, children: [] };
  });

  // 2. 组装树
  list.forEach((item) => {
    const node = map[item.id];
    if (item.parent_id === 0) {
      // 顶级节点
      tree.push(node);
    } else {
      // 子节点，挂到父节点下面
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
  tableData.value = await getRoleList();
  loading.value = false;
};

const fetchAllMenus = async () => {
  const res = await getAllMenus();
  menuTreeData.value = listToTree(res); // 转换成树
};

// --- 交互逻辑 ---

const handleAdd = () => {
  isEdit.value = false;
  dialogTitle.value = "新增角色";
  dialogVisible.value = true;

  formData.id = undefined;
  formData.name = "";
  formData.slug = "";
  formData.description = "";

  nextTick(() => {
    formRef.value?.clearValidate();
    treeRef.value?.setCheckedKeys([]); // 清空树勾选
  });
};

const handleEdit = async (row) => {
  isEdit.value = true;
  dialogTitle.value = "编辑角色";
  dialogVisible.value = true;

  // 回显基础信息
  formData.id = row.id;
  formData.name = row.name;
  formData.slug = row.slug;
  formData.description = row.description;

  // 回显权限勾选 (关键！)
  // 1. 先把树清空
  nextTick(async () => {
    treeRef.value?.setCheckedKeys([]);

    // 2. 去后端查这个角色有哪些权限
    const menuIds = await getRoleMenus(row.id);

    // 3. 勾选这些权限
    // 注意：Element Tree 有个特性，如果勾选了父节点，所有子节点都会被勾选。
    // 为了避免逻辑冲突，这里可以只勾选“叶子节点”，或者后端返回时处理。
    // 这里简单粗暴：直接勾选后端返回的所有 ID。
    treeRef.value?.setCheckedKeys(menuIds, false);
  });
};

const handleSubmit = async () => {
  await formRef.value.validate(async (valid) => {
    if (valid) {
      // 获取树形控件选中的 ID
      const checkedKeys = treeRef.value.getCheckedKeys();
      // 最好也加上半选中的节点 (half-checked)，即父菜单
      const halfCheckedKeys = treeRef.value.getHalfCheckedKeys();

      formData.menu_ids = [...checkedKeys, ...halfCheckedKeys];

      if (isEdit.value) {
        await updateRole(formData.id, formData);
        ElMessage.success("更新成功");
      } else {
        await createRole(formData);
        ElMessage.success("创建成功");
      }
      dialogVisible.value = false;
      fetchData();
    }
  });
};

const handleDelete = (row) => {
  ElMessageBox.confirm("确定删除该角色吗？", "警告", { type: "warning" }).then(
    async () => {
      await deleteRole(row.id);
      ElMessage.success("删除成功");
      fetchData();
    }
  );
};

onMounted(() => {
  fetchData();
  fetchAllMenus(); // 页面一加载就把菜单树准备好
});
</script>

<style scoped>
.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}
.tree-border {
  border: 1px solid #dcdfe6;
  border-radius: 4px;
  padding: 10px;
  max-height: 300px;
  overflow-y: auto;
  width: 100%;
}
</style>
