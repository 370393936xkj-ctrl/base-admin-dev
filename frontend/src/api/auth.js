import request from "../utils/request";

// 登录接口
export function login(username, password) {
  // 【关键点】：因为后端用的是 OAuth2PasswordRequestForm
  // 它要求数据格式必须是 "表单格式" (application/x-www-form-urlencoded)
  // 而不是默认的 JSON。所以我们用 URLSearchParams 来转换一下。
  const data = new URLSearchParams();
  data.append("username", username);
  data.append("password", password);

  return request({
    url: "/api/auth/login",
    method: "post",
    data: data,
  });
}
