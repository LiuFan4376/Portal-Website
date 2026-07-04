<template>
  <div class="empty-state">
    <h2>没有找到应用</h2>
    <p>换个关键词或分类试试。</p>
  </div>
</template>

<style scoped>
.empty-state {
  display: grid;
  place-items: center;
  min-height: 260px;
  border: 1px dashed #cbd5e1;
  border-radius: 8px;
  background: rgba(255, 255, 255, 0.8);
  color: #64748b;
}

h2,
p {
  margin: 0;
}
</style>
