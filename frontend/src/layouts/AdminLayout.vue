<template>
  <div class="flex min-h-screen flex-col md:flex-row">
    <aside class="bg-white p-4 shadow-sm md:w-60">
      <nav aria-label="Điều hướng quản trị" class="flex gap-4 md:flex-col">
        <RouterLink :to="{ name: 'admin-dashboard' }" class="text-primary-dark font-bold">
          Quản trị
        </RouterLink>
        <RouterLink :to="{ name: 'home' }" class="hover:underline">Về trang chủ</RouterLink>
      </nav>
    </aside>
    <main class="flex-1 px-4 py-8 md:px-8">
      <RouterView />
    </main>
  </div>
</template>
