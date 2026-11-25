<template>
  <div>
    <Navbar />
    <div class="auth-container">
      <div class="auth-card">
        <h2>Giriş Yap</h2>
        <form @submit.prevent="handleLogin">
          <div class="form-group">
            <label>E-posta Adresi</label>
            <input 
              v-model="email" 
              type="email" 
              placeholder="ornek@email.com" 
              required 
            />
          </div>

          <div class="form-group">
            <label>Şifre</label>
            <input 
              v-model="password" 
              type="password" 
              placeholder="••••••••" 
              required 
            />
          </div>

          <button type="submit" class="btn-submit" :disabled="loading">
            {{ loading ? 'Giriş Yapılıyor...' : 'Giriş Yap' }}
          </button>
        </form>

        <p class="auth-footer">
          Hesabınız yok mu? <router-link to="/register">Kayıt Olun</router-link>
        </p>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue';
import { useRouter } from 'vue-router';
import Navbar from '../components/Navbar.vue';
import api from '../api';

const router = useRouter();
const email = ref('');
const password = ref('');
const loading = ref(false);

const handleLogin = async () => {
  try {
    loading.value = true;

    // 1. Sizin urls.py dosyanızdaki 'auth/login/' adresine istek at
    const response = await api.post('auth/login/', {
      email: email.value,
      password: password.value
    });

    const accessToken = response.data.access;
    const refreshToken = response.data.refresh;

    localStorage.setItem('access_token', accessToken);
    localStorage.setItem('refresh_token', refreshToken);

    // 2. Kullanıcı yetkisini (is_staff) kontrol et
    try {
      const userRes = await api.get('me/', {
        headers: {
          Authorization: `Bearer ${accessToken}`
        }
      });

      const isStaff = userRes.data.is_staff;
      localStorage.setItem('is_staff', isStaff ? 'true' : 'false');

      if (isStaff) {
        router.push('/admin/rentals');
      } else {
        router.push('/');
      }
    } catch (meError) {
      console.error('Kullanıcı bilgisi alınamadı:', meError);
      localStorage.setItem('is_staff', 'false');
      router.push('/');
    }
  } catch (error) {
    console.error('Giriş hatası:', error.response?.data || error);
    alert('Giriş başarısız! Lütfen e-posta ve şifrenizi kontrol edin.');
  } finally {
    loading.value = false;
  }
};
</script>

<style scoped>
.auth-container {
  display: flex;
  justify-content: center;
  align-items: center;
  min-height: 80vh;
  padding: 1rem;
}

.auth-card {
  background: white;
  padding: 2rem;
  border-radius: 0.5rem;
  box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
  width: 100%;
  max-width: 400px;
}

h2 {
  text-align: center;
  margin-bottom: 1.5rem;
  color: #1f2937;
}

.form-group {
  margin-bottom: 1rem;
}

label {
  display: block;
  margin-bottom: 0.4rem;
  font-weight: 500;
  color: #374151;
}

input {
  width: 100%;
  padding: 0.6rem;
  border: 1px solid #d1d5db;
  border-radius: 0.375rem;
  box-sizing: border-box;
}

input:focus {
  outline: none;
  border-color: #2563eb;
}

.btn-submit {
  width: 100%;
  background-color: #2563eb;
  color: white;
  border: none;
  padding: 0.7rem;
  border-radius: 0.375rem;
  font-weight: bold;
  cursor: pointer;
  margin-top: 0.5rem;
}

.btn-submit:hover {
  background-color: #1d4ed8;
}

.btn-submit:disabled {
  background-color: #93c5fd;
  cursor: not-allowed;
}

.auth-footer {
  text-align: center;
  margin-top: 1rem;
  font-size: 0.9rem;
  color: #6b7280;
}

.auth-footer a {
  color: #2563eb;
  text-decoration: none;
  font-weight: 500;
}
</style>