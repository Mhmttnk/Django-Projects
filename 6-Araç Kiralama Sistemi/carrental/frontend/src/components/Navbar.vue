<template>
  <nav class="navbar">
    <div class="nav-container">
      <router-link to="/" class="brand">RentACar</router-link>
      
      <div class="nav-links">
        <router-link to="/" class="nav-item">Araçlar</router-link>
        <router-link to="/offices" class="nav-item">Ofisler</router-link>
        <router-link to="/about" class="nav-item">Hakkımızda</router-link>
        
        <template v-if="!isLoggedIn">
          <router-link to="/login" class="nav-item">Giriş Yap</router-link>
          <router-link to="/register" class="nav-btn">Kayıt Ol</router-link>
        </template>
        <template v-else>
          <router-link v-if="isStaff" to="/admin" class="nav-item">Yönetim Paneli</router-link>
          <button @click="handleLogout" class="nav-btn-logout">Çıkış Yap</button>
        </template>
      </div>
    </div>
  </nav>
</template>

<script setup>
import { computed } from 'vue';
import { useRouter } from 'vue-router';

const router = useRouter();

const isLoggedIn = computed(() => !!localStorage.getItem('access_token'));
const isStaff = computed(() => localStorage.getItem('is_staff') === 'true');

const handleLogout = () => {
  localStorage.removeItem('access_token');
  localStorage.removeItem('refresh_token');
  localStorage.removeItem('is_staff');
  router.push('/login');
};
</script>

<style scoped>
.navbar {
  background: rgba(15, 23, 42, 0.92);
  backdrop-filter: blur(10px);
  border-bottom: 1px solid rgba(255, 255, 255, 0.1);
  padding: 1rem 0;
  position: sticky;
  top: 0;
  z-index: 100;
}

.nav-container {
  max-width: 1200px;
  margin: 0 auto;
  padding: 0 1rem;
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.brand {
  color: #f8fafc;
  font-size: 1.4rem;
  font-weight: 700;
  text-decoration: none;
  letter-spacing: -0.5px;
}

.nav-links {
  display: flex;
  align-items: center;
  gap: 1.5rem;
}

.nav-item {
  color: #cbd5e1;
  text-decoration: none;
  font-weight: 500;
  transition: color 0.2s;
}

.nav-item:hover,
.nav-item.router-link-active {
  color: #60a5fa;
}

.nav-btn {
  background: #2563eb;
  color: white;
  padding: 0.5rem 1rem;
  border-radius: 0.45rem;
  text-decoration: none;
  font-weight: 600;
  transition: background 0.2s;
}

.nav-btn:hover {
  background: #1d4ed8;
}

.nav-btn-logout {
  background: rgba(239, 68, 68, 0.15);
  color: #f87171;
  border: 1px solid rgba(239, 68, 68, 0.3);
  padding: 0.45rem 0.9rem;
  border-radius: 0.45rem;
  cursor: pointer;
  font-weight: 500;
}

.nav-btn-logout:hover {
  background: rgba(239, 68, 68, 0.25);
}
</style>