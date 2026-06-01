export interface ProductVariation {
  variation_id: string;
  weight_grams: number;
  price: number;
  stock: number;
  sku: string;
}

export interface Product {
  product_id: string;
  name: string;
  description: string;
  category: string;
  is_active: boolean;
  variations: ProductVariation[];
  created_at: string;
}

export interface CartItem {
  product_id: string;
  variation_id: string;
  quantity: number;
  unit_price: number;
}

export interface Cart {
  session_id: string;
  user_id?: string;
  items: CartItem[];
  updated_at: string;
  total_amount: number;
}
