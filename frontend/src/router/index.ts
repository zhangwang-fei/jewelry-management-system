import { createRouter, createWebHistory } from 'vue-router'

const router = createRouter({
  history: createWebHistory(),
  routes: [
    {
      path: '/login',
      name: 'login',
      component: () => import('../views/LoginView.vue'),
    },
    {
      path: '/',
      component: () => import('../views/MainLayout.vue'),
      children: [
        { path: '', redirect: '/dashboard' },
        { path: 'dashboard', name: 'dashboard', component: () => import('../views/DashboardView.vue') },
        { path: 'tasks', name: 'tasks', component: () => import('../views/TaskCenterView.vue') },
        { path: 'people', name: 'people', component: () => import('../views/PeopleMgmtView.vue') },
        { path: 'goods', name: 'goods', component: () => import('../views/GoodsMgmtView.vue') },
        { path: 'scene', name: 'scene', component: () => import('../views/SceneOpsView.vue') },
        { path: 'ai', name: 'ai', component: () => import('../views/AIAssistantView.vue') },
        { path: 'review', name: 'review', component: () => import('../views/DataReviewView.vue') },
      ],
    },
  ],
})

export default router
