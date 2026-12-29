CREATE TABLE "users" (
  "id" uuid PRIMARY KEY,
  "email" varchar(255) UNIQUE NOT NULL,
  "password_hash" varchar(255) NOT NULL,
  "full_name" varchar(150),
  "avatar_url" text,
  "role" varchar(20) NOT NULL DEFAULT 'CUSTOMER',
  "is_active" boolean NOT NULL DEFAULT true,
  "created_at" timestamptz NOT NULL
);

CREATE TABLE "addresses" (
  "id" uuid PRIMARY KEY,
  "user_id" uuid NOT NULL,
  "recipient" varchar(150) NOT NULL,
  "phone" varchar(20) NOT NULL,
  "detail" text NOT NULL,
  "city" varchar(100) NOT NULL,
  "is_default" boolean NOT NULL DEFAULT false
);

CREATE TABLE "shops" (
  "id" uuid PRIMARY KEY,
  "owner_id" uuid UNIQUE NOT NULL,
  "name" varchar(150) NOT NULL,
  "logo_url" text,
  "banner_url" text,
  "status" varchar(20) NOT NULL DEFAULT 'PENDING',
  "created_at" timestamptz NOT NULL
);

CREATE TABLE "categories" (
  "id" uuid PRIMARY KEY,
  "parent_id" uuid,
  "name" varchar(150) NOT NULL,
  "image_url" text
);

CREATE TABLE "products" (
  "id" uuid PRIMARY KEY,
  "shop_id" uuid NOT NULL,
  "category_id" uuid NOT NULL,
  "name" varchar(255) NOT NULL,
  "description" text,
  "status" varchar(20) NOT NULL DEFAULT 'DRAFT',
  "created_at" timestamptz NOT NULL
);

CREATE TABLE "product_images" (
  "id" uuid PRIMARY KEY,
  "product_id" uuid NOT NULL,
  "url" text NOT NULL,
  "sort_order" int NOT NULL DEFAULT 0
);

CREATE TABLE "product_variants" (
  "id" uuid PRIMARY KEY,
  "product_id" uuid NOT NULL,
  "sku" varchar(100) UNIQUE NOT NULL,
  "label" varchar(255) NOT NULL,
  "price_vnd" numeric(14,0) NOT NULL,
  "image_url" text
);

CREATE TABLE "inventory" (
  "variant_id" uuid PRIMARY KEY,
  "available_qty" int NOT NULL DEFAULT 0,
  "reserved_qty" int NOT NULL DEFAULT 0
);

CREATE TABLE "carts" (
  "id" uuid PRIMARY KEY,
  "user_id" uuid UNIQUE NOT NULL
);

CREATE TABLE "cart_items" (
  "id" uuid PRIMARY KEY,
  "cart_id" uuid NOT NULL,
  "variant_id" uuid NOT NULL,
  "quantity" int NOT NULL
);

CREATE TABLE "checkout_groups" (
  "id" uuid PRIMARY KEY,
  "user_id" uuid NOT NULL,
  "voucher_id" uuid,
  "discount_vnd" numeric(14,0) NOT NULL DEFAULT 0,
  "total_vnd" numeric(14,0) NOT NULL,
  "created_at" timestamptz NOT NULL
);

CREATE TABLE "orders" (
  "id" uuid PRIMARY KEY,
  "checkout_group_id" uuid NOT NULL,
  "user_id" uuid NOT NULL,
  "shop_id" uuid NOT NULL,
  "status" varchar(30) NOT NULL,
  "total_vnd" numeric(14,0) NOT NULL,
  "shipping_address" jsonb NOT NULL,
  "created_at" timestamptz NOT NULL
);

CREATE TABLE "order_items" (
  "id" uuid PRIMARY KEY,
  "order_id" uuid NOT NULL,
  "variant_id" uuid NOT NULL,
  "product_name" varchar(255) NOT NULL,
  "variant_label" varchar(255) NOT NULL,
  "quantity" int NOT NULL,
  "unit_price_vnd" numeric(14,0) NOT NULL
);

CREATE TABLE "payments" (
  "id" uuid PRIMARY KEY,
  "checkout_group_id" uuid NOT NULL,
  "provider" varchar(20) NOT NULL,
  "status" varchar(20) NOT NULL,
  "amount_vnd" numeric(14,0) NOT NULL,
  "gateway_txn_ref" varchar(100) UNIQUE,
  "created_at" timestamptz NOT NULL
);

CREATE TABLE "reviews" (
  "id" uuid PRIMARY KEY,
  "order_item_id" uuid UNIQUE NOT NULL,
  "user_id" uuid NOT NULL,
  "rating" int NOT NULL,
  "comment" text,
  "created_at" timestamptz NOT NULL
);

CREATE TABLE "review_images" (
  "id" uuid PRIMARY KEY,
  "review_id" uuid NOT NULL,
  "image_url" text NOT NULL,
  "sort_order" int NOT NULL DEFAULT 0
);

CREATE TABLE "banners" (
  "id" uuid PRIMARY KEY,
  "title" varchar(150) NOT NULL,
  "image_url" text NOT NULL,
  "link_url" text,
  "sort_order" int NOT NULL DEFAULT 0,
  "starts_at" timestamptz,
  "ends_at" timestamptz,
  "is_active" boolean NOT NULL DEFAULT true,
  "created_at" timestamptz NOT NULL
);

CREATE TABLE "vouchers" (
  "id" uuid PRIMARY KEY,
  "code" varchar(50) UNIQUE NOT NULL,
  "discount_vnd" numeric(14,0) NOT NULL,
  "valid_from" timestamptz,
  "valid_until" timestamptz
);

CREATE TABLE "outbox_events" (
  "id" uuid PRIMARY KEY,
  "event_type" varchar(100) NOT NULL,
  "payload" jsonb NOT NULL,
  "published_at" timestamptz,
  "created_at" timestamptz NOT NULL
);

CREATE UNIQUE INDEX ON "cart_items" ("cart_id", "variant_id");

ALTER TABLE "addresses" ADD FOREIGN KEY ("user_id") REFERENCES "users" ("id") DEFERRABLE INITIALLY IMMEDIATE;

ALTER TABLE "shops" ADD FOREIGN KEY ("owner_id") REFERENCES "users" ("id") DEFERRABLE INITIALLY IMMEDIATE;

ALTER TABLE "categories" ADD FOREIGN KEY ("parent_id") REFERENCES "categories" ("id") DEFERRABLE INITIALLY IMMEDIATE;

ALTER TABLE "products" ADD FOREIGN KEY ("shop_id") REFERENCES "shops" ("id") DEFERRABLE INITIALLY IMMEDIATE;

ALTER TABLE "products" ADD FOREIGN KEY ("category_id") REFERENCES "categories" ("id") DEFERRABLE INITIALLY IMMEDIATE;

ALTER TABLE "product_images" ADD FOREIGN KEY ("product_id") REFERENCES "products" ("id") DEFERRABLE INITIALLY IMMEDIATE;

ALTER TABLE "product_variants" ADD FOREIGN KEY ("product_id") REFERENCES "products" ("id") DEFERRABLE INITIALLY IMMEDIATE;

ALTER TABLE "inventory" ADD FOREIGN KEY ("variant_id") REFERENCES "product_variants" ("id") DEFERRABLE INITIALLY IMMEDIATE;

ALTER TABLE "carts" ADD FOREIGN KEY ("user_id") REFERENCES "users" ("id") DEFERRABLE INITIALLY IMMEDIATE;

ALTER TABLE "cart_items" ADD FOREIGN KEY ("cart_id") REFERENCES "carts" ("id") DEFERRABLE INITIALLY IMMEDIATE;

ALTER TABLE "cart_items" ADD FOREIGN KEY ("variant_id") REFERENCES "product_variants" ("id") DEFERRABLE INITIALLY IMMEDIATE;

ALTER TABLE "checkout_groups" ADD FOREIGN KEY ("user_id") REFERENCES "users" ("id") DEFERRABLE INITIALLY IMMEDIATE;

ALTER TABLE "checkout_groups" ADD FOREIGN KEY ("voucher_id") REFERENCES "vouchers" ("id") DEFERRABLE INITIALLY IMMEDIATE;

ALTER TABLE "orders" ADD FOREIGN KEY ("checkout_group_id") REFERENCES "checkout_groups" ("id") DEFERRABLE INITIALLY IMMEDIATE;

ALTER TABLE "orders" ADD FOREIGN KEY ("user_id") REFERENCES "users" ("id") DEFERRABLE INITIALLY IMMEDIATE;

ALTER TABLE "orders" ADD FOREIGN KEY ("shop_id") REFERENCES "shops" ("id") DEFERRABLE INITIALLY IMMEDIATE;

ALTER TABLE "order_items" ADD FOREIGN KEY ("order_id") REFERENCES "orders" ("id") DEFERRABLE INITIALLY IMMEDIATE;

ALTER TABLE "order_items" ADD FOREIGN KEY ("variant_id") REFERENCES "product_variants" ("id") DEFERRABLE INITIALLY IMMEDIATE;

ALTER TABLE "payments" ADD FOREIGN KEY ("checkout_group_id") REFERENCES "checkout_groups" ("id") DEFERRABLE INITIALLY IMMEDIATE;

ALTER TABLE "reviews" ADD FOREIGN KEY ("order_item_id") REFERENCES "order_items" ("id") DEFERRABLE INITIALLY IMMEDIATE;

ALTER TABLE "reviews" ADD FOREIGN KEY ("user_id") REFERENCES "users" ("id") DEFERRABLE INITIALLY IMMEDIATE;

ALTER TABLE "review_images" ADD FOREIGN KEY ("review_id") REFERENCES "reviews" ("id") DEFERRABLE INITIALLY IMMEDIATE;
