<template>
  <div class="workflow-view">
    <header class="header">
      <h1>岁安 - 工作流路线图</h1>
      <nav>
        <router-link to="/" class="nav-link">对话</router-link>
        <router-link to="/workflow" class="nav-link active">工作流</router-link>
        <router-link to="/history" class="nav-link">历史</router-link>
      </nav>
    </header>
    
    <main class="main-content">
      <div class="workflow-container">
        <div class="workflow-header">
          <h2>工作流可视化</h2>
          <div class="status-badge">
            <span class="status-dot" :class="{ connected: isConnected }"></span>
            <span>{{ isConnected ? '实时连接' : '未连接' }}</span>
          </div>
        </div>
        
        <div class="workflow-steps">
          <div
            v-for="(step, index) in workflowSteps"
            :key="index"
            :class="['step', step.step_type, { completed: step.status === 'completed' }]"
          >
            <div class="step-header">
              <span class="step-name">{{ step.step_name }}</span>
              <span class="step-type">{{ step.step_type }}</span>
            </div>
            <div class="step-data">{{ step.data?.description || '' }}</div>
          </div>
        </div>
      </div>
    </main>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted, onUnmounted } from 'vue'

interface WorkflowStep {
  step_id: string
  step_name: string
  step_type: string
  status: string
  data?: {
    description?: string
  }
}

const workflowSteps = ref<WorkflowStep[]>([])
const isConnected = ref(false)
let eventSource: EventSource | null = null

const connectSSE = () => {
  eventSource = new EventSource('/api/workflow/stream')
  
  eventSource.onopen = () => {
    isConnected.value = true
  }
  
  eventSource.onmessage = (event) => {
    if (event.data.startsWith(':heartbeat')) return
    
    try {
      const data = JSON.parse(event.data)
      if (data.steps) {
        workflowSteps.value = data.steps
      }
    } catch (error) {
      console.error('Failed to parse workflow data:', error)
    }
  }
  
  eventSource.onerror = () => {
    isConnected.value = false
  }
}

onMounted(() => {
  connectSSE()
})

onUnmounted(() => {
  if (eventSource) {
    eventSource.close()
  }
})
</script>

<style scoped>
.workflow-view {
  min-height: 100vh;
  background: linear-gradient(135deg, #1a1a2e 0%, #16213e 50%, #0f3460 100%);
  color: #e0e0e0;
}

.header {
  background: rgba(0,0,0,0.3);
  backdrop-filter: blur(10px);
  border-bottom: 1px solid rgba(255,255,255,0.1);
  padding: 20px 30px;
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.header h1 {
  font-size: 24px;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.nav-link {
  color: #888;
  text-decoration: none;
  padding: 8px 16px;
  border-radius: 6px;
  transition: all 0.3s;
}

.nav-link:hover,
.nav-link.active {
  color: #fff;
  background: rgba(255,255,255,0.1);
}

.main-content {
  padding: 20px;
  display: flex;
  justify-content: center;
}

.workflow-container {
  width: 100%;
  max-width: 1000px;
  background: rgba(255,255,255,0.05);
  border-radius: 12px;
  padding: 24px;
}

.workflow-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
}

.status-badge {
  display: flex;
  align-items: center;
  gap: 8px;
  padding: 8px 16px;
  border-radius: 20px;
  background: rgba(255,255,255,0.05);
  border: 1px solid rgba(255,255,255,0.1);
}

.status-dot {
  width: 8px;
  height: 8px;
  border-radius: 50%;
  background: #666;
}

.status-dot.connected {
  background: #4CAF50;
  box-shadow: 0 0 8px #4CAF50;
}

.step {
  padding: 16px;
  margin-bottom: 12px;
  border-radius: 8px;
  background: rgba(255,255,255,0.03);
  border: 1px solid rgba(255,255,255,0.1);
}

.step.completed {
  border-color: rgba(76, 175, 80, 0.3);
}

.step-header {
  display: flex;
  justify-content: space-between;
  margin-bottom: 8px;
}

.step-name {
  font-weight: 500;
  color: #fff;
}

.step-type {
  font-size: 12px;
  color: #888;
  padding: 2px 8px;
  border-radius: 4px;
  background: rgba(255,255,255,0.1);
}

.step-data {
  font-size: 14px;
  color: #aaa;
}
</style>
