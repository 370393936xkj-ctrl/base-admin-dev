<template>
  <div
    class="min-h-screen w-full bg-background flex items-center justify-center relative overflow-hidden selection:bg-primary/20 selection:text-primary"
  >
    <div
      class="absolute top-0 left-0 w-96 h-96 bg-primary/20 rounded-full blur-[100px] -translate-x-1/2 -translate-y-1/2 pointer-events-none mix-blend-multiply dark:mix-blend-screen"
    ></div>
    <div
      class="absolute bottom-0 right-0 w-96 h-96 bg-teal-400/20 dark:bg-teal-600/20 rounded-full blur-[100px] translate-x-1/2 translate-y-1/2 pointer-events-none mix-blend-multiply dark:mix-blend-screen"
    ></div>

    <div
      class="w-full max-w-md bg-card border border-border rounded-2xl p-8 shadow-xl z-10 mx-4 transition-colors duration-300"
    >
      <div class="text-center mb-8">
        <div
          class="inline-flex items-center justify-center w-12 h-12 rounded-xl bg-primary/10 text-primary mb-4 shadow-sm"
        >
          <svg
            width="24"
            height="24"
            viewBox="0 0 24 24"
            fill="none"
            stroke="currentColor"
            stroke-width="3"
            stroke-linecap="round"
            stroke-linejoin="round"
          >
            <path d="M12 2L2 7l10 5 10-5-10-5zM2 17l10 5 10-5M2 12l10 5 10-5" />
          </svg>
        </div>
        <h1 class="text-2xl font-bold text-foreground tracking-tight">
          Base Admin
        </h1>
        <p class="text-sm text-muted-foreground mt-2">
          Enter your credentials to access the workspace
        </p>
      </div>

      <el-form :model="formData" size="large" class="space-y-5">
        <el-form-item>
          <el-input
            v-model="formData.username"
            placeholder="Username"
            :prefix-icon="User"
            class="!h-11"
          />
        </el-form-item>

        <el-form-item>
          <el-input
            v-model="formData.password"
            type="password"
            placeholder="Password"
            show-password
            :prefix-icon="Lock"
            @keyup.enter="handleLogin"
            class="!h-11"
          />
        </el-form-item>

        <el-form-item>
          <el-button
            type="primary"
            class="w-full !h-11 !text-base !font-bold !rounded-lg shadow-lg shadow-primary/30 hover:shadow-primary/40 transition-all"
            :loading="loading"
            @click="handleLogin"
          >
            Sign In
          </el-button>
        </el-form-item>
      </el-form>

      <div class="mt-6 text-center">
        <p class="text-xs text-muted-foreground">
          Protected by reCAPTCHA and Subject to the
          <span class="text-primary cursor-pointer hover:underline"
            >Privacy Policy</span
          >.
        </p>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from "vue";
import { useRouter } from "vue-router";
import { ElMessage } from "element-plus";
import { User, Lock } from "@element-plus/icons-vue";
import { useAuthStore } from "../stores/auth";

const authStore = useAuthStore();
const router = useRouter();
const loading = ref(false);
const formData = ref({ username: "", password: "" });

const handleLogin = async () => {
  if (!formData.value.username || !formData.value.password) {
    ElMessage.warning("请输入用户名和密码");
    return;
  }
  try {
    loading.value = true;
    await authStore.login(formData.value.username, formData.value.password);
    ElMessage.success("登录成功");
    router.push("/");
  } catch (error) {
    console.error(error);
  } finally {
    loading.value = false;
  }
};
</script>
