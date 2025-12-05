import request from "../utils/request";

// 1. 获取所有菜单
export function getAllMenus() {
  return request({
    url: "/api/menus/",
    method: "get",
  });
}

// 2. 【新增】创建菜单
export function createMenu(data) {
  return request({
    url: "/api/menus/",
    method: "post",
    data,
  });
}

// 3. 【新增】更新菜单
export function updateMenu(id, data) {
  return request({
    url: `/api/menus/${id}`,
    method: "put",
    data,
  });
}

// 4. 【新增】删除菜单
export function deleteMenu(id) {
  return request({
    url: `/api/menus/${id}`,
    method: "delete",
  });
}
