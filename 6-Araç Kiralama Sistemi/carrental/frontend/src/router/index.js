import { createRouter, createWebHistory } from 'vue-router'
import HomeView from '../views/HomeView.vue'
import OfficesView from '../views/OfficesView.vue'
import AboutView from '../views/AboutView.vue'
import LoginView from '../views/LoginView.vue'
import RegisterView from '../views/RegisterView.vue'
import RentalsView from '../views/RentalsView.vue'
import AdminRentalsView from '../views/AdminRentalsView.vue'

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    {
      path: '/',
      name: 'home',
      component: HomeView
    },
    {
      path: '/offices',
      name: 'offices',
      component: OfficesView
    },
    {
      path: '/about',
      name: 'about',
      component: AboutView
    },
    {
      path: '/login',
      name: 'login',
      component: LoginView
    },
    {
      path: '/register',
      name: 'register',
      component: RegisterView
    },
    {
      path: '/rentals',
      name: 'rentals',
      component: RentalsView
    },
    {
      path: '/admin',
      name: 'admin',
      component: AdminRentalsView
    }
  ]
})

export default router