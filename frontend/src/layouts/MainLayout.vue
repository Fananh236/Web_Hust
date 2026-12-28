<template>
  <div class="flex min-h-screen flex-col">
    <header class="bg-primary text-white">
      <nav
        aria-label="Điều hướng chính"
        class="mx-auto flex max-w-6xl flex-wrap items-center gap-x-6 gap-y-2 px-4 py-4"
      >
        <RouterLink :to="{ name: 'home' }" class="mr-auto text-xl font-bold">
          Shopee Clone
        </RouterLink>
        <RouterLink :to="{ name: 'cart' }" class="hover:underline">Giỏ hàng</RouterLink>
        <RouterLink :to="{ name: 'login' }" class="hover:underline">Đăng nhập</RouterLink>
        <RouterLink :to="{ name: 'register' }" class="hover:underline">Đăng ký</RouterLink>
      </nav>
    </header>
    <main class="mx-auto w-full max-w-6xl flex-1 px-4 py-8">
      <RouterView />
    </main>
  </div>
</template>
