import { createRouter, createWebHistory } from 'vue-router'
import HomeView from '../views/HomeView.vue'
import DirectivasView from '@/views/DirectivasView.vue'
import UsuariosView from '@/views/UsuariosView.vue'
const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    {
      path: '/',
      name: 'home',
      component: HomeView,
    },
    {
      path: '/directivas',
      name: 'directivas',
      component: DirectivasView,
    },
      {
      path: '/usuarios',
      name: 'usuarios',
      component: UsuariosView,
    }
  ],
})

export default router
