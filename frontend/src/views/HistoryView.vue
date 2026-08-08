<template>
  <div class="history-view">
    <header class="header">
      <h1>岁安 - 对话历史</h1>
      <nav>
        <router-link to="/" class="nav-link">对话</router-link>
        <router-link to="/workflow" class="nav-link">工作流</router-link>
        <router-link to="/history" class="nav-link active">历史</router-link>
      </nav>
    </header>
    
    <main class="main-content">
      <div class="history-container">
        <h2>对话记录</h2>
        <div v-if="loading" class="loading">加载中...</div>
        <div v-else-if="conversations.length === 0" class="empty">暂无对话记录</div>
        <div v-else class="conversation-list">
          <div
            v-for="conv in conversations"
            :key="conv.id"
            class="conversation-item"
          >
            <div class="conv-header">
              <span class="conv-title">{{ conv.summary || '未命名对话' }}</span>
              <span class="conv-time">{{ conv.created_at }}</span>
            </div>
            <div class="conv-messages">
              <div
                v-for="msg in getMessagesByConversation(conv.id)"
                :key="msg.id"
                :class="['message', msg.role]"
              >
                <span class="role">{{ msg.role === 'user' ? '用户' : '助手' }}</span>
                <span class="content">{{ msg.content }}</span>
              </div>
            </div>
          </div>
        </div>
      </div>
    </main>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { fetchHistory } from '../api/client'

interface Conversation {
  id: number
  user_id: number
  summary: string
  created_at: string
}

interface Message {
  id: number
  conversation_id: number
  role: string
  content: string
  created_at: string
}

const conversations = ref<Conversation[]>([])
const messages = ref<Message[]>([])
const loading = ref(true)

const getMessagesByConversation = (conversationId: number) => {
  return messages.value.filter(m => m.conversation_id === conversationId)
}

onMounted(async () => {
  try {
    const data = await fetchHistory()
    conversations.value = data.conversations || []
    messages.value = data.messages || []
  } catch (error) {
    console.error('Failed to fetch history:', error)
  } finally {
    loading.value = false
  }
})
</script>

<style scoped>
.history-view {
  min-height: 100vh;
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

.history-container {
  width: 100%;
  max-width: 800px;
  background: white;
  border-radius: 12px;
  padding: 24px;
  box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
}

.history-container h2 {
  margin-bottom: 20px;
  color: #333;
}

.loading,
.empty {
  text-align: center;
  padding: 40px;
  color: #888;
}

.conversation-item {
  border-bottom: 1px solid #eee;
  padding: 16px 0;
}

.conv-header {
  display: flex;
  justify-content: space-between;
  margin-bottom: 12px;
}

.conv-title {
  font-weight: 500;
  color: #333;
}

.conv-time {
  font-size: 12px;
  color: #888;
}

.message {
  padding: 8px 0;
  display: flex;
  gap: 8px;
}

.message .role {
  font-weight: 500;
  min-width: 40px;
}

.message.user .role {
  color: #409eff;
}

.message.assistant .role {
  color: #67c23a;
}

.message .content {
  color: #666;
}
</style>
