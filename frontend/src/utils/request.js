import axios from "axios";
import { ElMessage } from "element-plus"; // 【新增】引入弹窗组件

const service = axios.create({
  // ✅ 从环境变量读取
  // import.meta.env 是 Vite 专用的环境变量对象
  // 开发环境：强制走 Vite proxy（同域 /api/**），彻底避免 CORS
  // 生产构建：允许通过 VITE_API_URL 指向后端
  baseURL: import.meta.env.DEV ? "" : import.meta.env.VITE_API_URL || "",
  timeout: 5000,
});

// 请求拦截器
service.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem("token");
    if (token) {
      config.headers["Authorization"] = `Bearer ${token}`;
    }
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

// 响应拦截器
service.interceptors.response.use(
  (response) => {
    // 如果后端返回 200，直接把数据吐出来
    return response.data;
  },
  (error) => {
    let message = "请求失败，请稍后重试";

    // 1. 判断有没有响应体 (服务器响应了，但状态码不是 2xx)
    if (error.response) {
      const data = error.response.data;

      // 优先读取我们自定义的统一格式 { code: 400, message: "..." }
      if (data && data.message) {
        message = data.message;
      }
      // 兼容 FastAPI 默认的报错格式 { detail: "..." }
      else if (data && data.detail) {
        // 如果 detail 是数组 (参数校验错误)，转成字符串
        if (Array.isArray(data.detail)) {
          message = data.detail.map((e) => e.msg).join("; ");
        } else {
          message = data.detail;
        }
      }
      // 或者是 HTTP 状态码文本
      else {
        message = `请求错误 ${error.response.status}: ${error.response.statusText}`;
      }
    }
    // 2. 没有响应体 (网络断了，或者超时)
    else if (error.request) {
      message = "网络连接超时或服务器异常";
    }

    // 【新增】统一弹窗提示
    // 避免 401 报错弹窗太多（因为 401 通常会触发跳转登录页，可以选做）
    // 这里我们先全都弹出来，让用户知道发生了什么
    ElMessage.error(message);

    console.error("API Error:", error);
    return Promise.reject(error);
  }
);

export default service;
