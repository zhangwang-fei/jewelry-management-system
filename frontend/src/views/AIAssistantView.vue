<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { getQuickQuestions, aiChat, getAISuggestions, adoptSuggestion } from '../api/ai'
import { useAppStore } from '../stores/app'

const app = useAppStore()
const questions = ref<string[]>([])
const suggestions = ref<any[]>([])
const chatMessages = ref<Array<{ role: string; content: string }>>([])
const inputText = ref('')
const loading = ref(false)

onMounted(async () => {
  const [q, s] = await Promise.all([getQuickQuestions(), getAISuggestions()])
  questions.value = q
  suggestions.value = s
  chatMessages.value = [{ role: 'ai', content: '你好！我是珠宝通AI管理助手。我可以帮你分析门店运营数据，给出人效提升、货品优化、场景管理的专业建议。请点击下方快捷问题或直接输入。' }]
})

async function quickAsk(q: string) {
  chatMessages.value.push({ role: 'user', content: q })
  chatMessages.value.push({ role: 'ai', content: '🤔 分析中...' })
  loading.value = true
  try {
    const res = await aiChat(q)
    chatMessages.value[chatMessages.value.length - 1].content = res.answer
  } catch {
    chatMessages.value[chatMessages.value.length - 1].content = 'AI服务暂时不可用，请稍后重试。'
  } finally {
    loading.value = false
  }
}

async function sendMessage() {
  const text = inputText.value.trim()
  if (!text) return
  inputText.value = ''
  await quickAsk(text)
}

async function handleAdopt(id: number) {
  await adoptSuggestion(id)
  const s = suggestions.value.find(x => x.id === id)
  if (s) s.status = '已采纳'
  app.showToast('建议已采纳', 'success')
}
</script>

<template>
  <div class="ai-assistant">
    <div class="ai-layout">
      <!-- Chat Panel -->
      <div class="card chat-panel">
        <div class="section-title">🤖 AI对话</div>
        <div class="chat-messages">
          <div
            v-for="(msg, i) in chatMessages"
            :key="i"
            :class="['chat-msg', msg.role]"
          >{{ msg.content }}</div>
        </div>
        <div class="chat-input-row">
          <input
            v-model="inputText"
            class="chat-input"
            placeholder="输入问题..."
            @keyup.enter="sendMessage"
            :disabled="loading"
          />
          <button class="btn btn-gold btn-sm" @click="sendMessage" :disabled="loading">发送</button>
        </div>
        <div class="quick-questions">
          <div
            v-for="q in questions" :key="q"
            class="quick-chip"
            @click="quickAsk(q)"
          >{{ q }}</div>
        </div>
      </div>

      <!-- Suggestions Panel -->
      <div class="suggestions-panel">
        <div class="section-title">📊 AI管理建议</div>
        <div
          v-for="s in suggestions" :key="s.id"
          class="card ai-card"
        >
          <div class="ai-header">
            <span :class="['badge', `badge-${s.category === '员工管理' ? 'people' : s.category === '货品运营' ? 'goods' : 'place'}`]">{{ s.category }}</span>
            <div class="ai-confidence">置信度 <strong>{{ s.confidence }}%</strong></div>
          </div>
          <h4 class="ai-title">{{ s.title }}</h4>
          <p class="ai-evidence">📊 {{ s.evidence }}</p>
          <p class="ai-rec">💡 {{ s.recommendation }}</p>
          <p class="ai-impact">🎯 {{ s.impact }}</p>
          <div class="ai-actions">
            <button
              v-if="s.status !== '已采纳'"
              class="btn btn-gold btn-xs"
              @click="handleAdopt(s.id)"
            >采纳</button>
            <span v-else class="badge badge-success">✅ 已采纳</span>
            <span v-if="s.adopted_by" class="adopted-count">{{ s.adopted_by }}家已采纳</span>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.ai-layout { display: flex; gap: 14px; }

.chat-panel { flex: 1; display: flex; flex-direction: column; }
.chat-messages {
  flex: 1; max-height: 260px; overflow-y: auto;
  padding: 8px 0; display: flex; flex-direction: column; gap: 8px;
}
.chat-msg {
  padding: 8px 12px; border-radius: var(--radius);
  font-size: 12px; line-height: 1.6; max-width: 85%; white-space: pre-wrap;
}
.chat-msg.user { background: var(--gold-bg); color: var(--text-primary); align-self: flex-end; }
.chat-msg.ai { background: var(--bg-elevated); color: var(--text-secondary); align-self: flex-start; }

.chat-input-row { display: flex; gap: 8px; margin-top: 8px; }
.chat-input {
  flex: 1; padding: 8px 12px;
  background: var(--bg-input); border: 1px solid var(--border-subtle);
  border-radius: var(--radius); color: var(--text-primary); font-size: 12px;
  outline: none; font-family: inherit;
}
.chat-input:focus { border-color: var(--gold-border); }

.quick-questions { display: flex; flex-wrap: wrap; gap: 6px; margin-top: 8px; }
.quick-chip {
  padding: 4px 12px; background: var(--bg-input);
  border: 1px solid var(--border-subtle); border-radius: 20px;
  color: var(--text-secondary); font-size: 11px; cursor: pointer;
  transition: all var(--tr);
}
.quick-chip:hover { border-color: var(--gold-border); color: var(--gold); }

.suggestions-panel {
  flex: 1; max-width: 420px;
  overflow-y: auto; max-height: calc(100vh - 100px);
}

.ai-card { margin-bottom: 10px; }
.ai-header { display: flex; align-items: center; justify-content: space-between; margin-bottom: 8px; }
.ai-confidence { font-size: 11px; color: var(--text-muted); }
.ai-confidence strong { color: var(--gold); }
.ai-title { font-size: 14px; color: var(--text-primary); margin-bottom: 6px; }
.ai-evidence { font-size: 11px; color: var(--text-muted); margin-bottom: 6px; }
.ai-rec { font-size: 12px; color: var(--text-secondary); margin-bottom: 4px; line-height: 1.5; }
.ai-impact { font-size: 11px; color: var(--gold); margin-bottom: 8px; }
.ai-actions { display: flex; align-items: center; gap: 8px; }
.adopted-count { font-size: 10px; color: var(--text-muted); }
</style>
