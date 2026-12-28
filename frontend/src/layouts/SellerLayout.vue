<template>
  <div class="flex min-h-screen flex-col md:flex-row">
    <aside class="bg-white p-4 shadow-sm md:w-60">
      <nav aria-label="Điều hướng người bán" class="flex gap-4 md:flex-col">
        <RouterLink :to="{ name: 'seller-dashboard' }" class="text-primary-dark font-bold">
          Kênh người bán
        </RouterLink>
        <RouterLink :to="{ name: 'home' }" class="hover:underline">Về trang chủ</RouterLink>
      </nav>
    </aside>
    <main class="flex-1 px-4 py-8 md:px-8">
      <RouterView />
    </main>
  </div>
</template>
