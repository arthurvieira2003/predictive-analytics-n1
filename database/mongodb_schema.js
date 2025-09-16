// MongoDB Schema para Sistema de Recomendação E-commerce

// ===========================================
// COLLECTION: users
// ===========================================
db.users.insertOne({
  _id: ObjectId("507f1f77bcf86cd799439011"),
  user_id: "user_12345",
  profile: {
    name: "João Silva",
    email: "joao.silva@email.com",
    age: 35,
    gender: "M",
    location: {
      city: "São Paulo",
      state: "SP",
      coordinates: [-23.5505, -46.6333],
    },
    preferences: {
      categories: ["eletrônicos", "livros", "casa"],
      price_range: {
        min: 50,
        max: 500,
      },
      brands: ["Apple", "Samsung", "Amazon"],
    },
  },
  behavior: {
    total_orders: 15,
    total_spent: 2500.0,
    avg_order_value: 166.67,
    last_login: ISODate("2024-01-15T10:30:00Z"),
    device_preference: "mobile",
    session_frequency: "daily",
  },
  classification: {
    customer_tier: "VIP",
    risk_level: "low",
    churn_probability: 0.15,
    lifetime_value: 3500.0,
  },
  created_at: ISODate("2023-06-01T00:00:00Z"),
  updated_at: ISODate("2024-01-15T10:30:00Z"),
});

// ===========================================
// COLLECTION: products
// ===========================================
db.products.insertOne({
  _id: ObjectId("507f1f77bcf86cd799439012"),
  product_id: "prod_67890",
  basic_info: {
    name: "iPhone 15 Pro",
    category: "eletrônicos",
    subcategory: "smartphones",
    brand: "Apple",
    price: 8999.0,
    description: "Smartphone Apple iPhone 15 Pro 128GB",
  },
  attributes: {
    color: ["azul", "preto", "branco"],
    storage: ["128GB", "256GB", "512GB"],
    features: ["5G", "câmera_pro", "face_id"],
    dimensions: {
      weight: 187,
      height: 146.6,
      width: 70.6,
      depth: 8.25,
    },
  },
  performance: {
    views_count: 15420,
    purchases_count: 234,
    conversion_rate: 0.015,
    avg_rating: 4.8,
    reviews_count: 89,
    demand_level: "high",
  },
  recommendations: {
    similar_products: [
      "prod_67891", // iPhone 15
      "prod_67892", // Samsung Galaxy S24
      "prod_67893", // iPhone 14 Pro
    ],
    frequently_bought_together: [
      "prod_67894", // Capa protetora
      "prod_67895", // Carregador wireless
    ],
  },
  created_at: ISODate("2023-09-15T00:00:00Z"),
  updated_at: ISODate("2024-01-15T12:00:00Z"),
});

// ===========================================
// COLLECTION: user_interactions
// ===========================================
db.user_interactions.insertOne({
  _id: ObjectId("507f1f77bcf86cd799439013"),
  user_id: "user_12345",
  product_id: "prod_67890",
  interaction_type: "view",
  session_id: "sess_abc123",
  timestamp: ISODate("2024-01-15T14:30:00Z"),
  context: {
    page: "product_detail",
    referrer: "search_results",
    device: "mobile",
    location: {
      city: "São Paulo",
      coordinates: [-23.5505, -46.6333],
    },
  },
  duration: 45, // segundos
  metadata: {
    search_query: "iphone 15 pro",
    filters_applied: ["brand:apple", "price:8000-10000"],
    scroll_depth: 0.8,
  },
});

// ===========================================
// COLLECTION: orders
// ===========================================
db.orders.insertOne({
  _id: ObjectId("507f1f77bcf86cd799439014"),
  order_id: "order_98765",
  user_id: "user_12345",
  items: [
    {
      product_id: "prod_67890",
      quantity: 1,
      unit_price: 8999.0,
      total_price: 8999.0,
    },
    {
      product_id: "prod_67894",
      quantity: 1,
      unit_price: 199.0,
      total_price: 199.0,
    },
  ],
  order_details: {
    total_amount: 9198.0,
    discount: 200.0,
    final_amount: 8998.0,
    payment_method: "credit_card",
    shipping_address: {
      street: "Rua das Flores, 123",
      city: "São Paulo",
      state: "SP",
      zip_code: "01234-567",
    },
  },
  status: "delivered",
  created_at: ISODate("2024-01-10T16:45:00Z"),
  delivered_at: ISODate("2024-01-12T14:20:00Z"),
});

// ===========================================
// COLLECTION: recommendations
// ===========================================
db.recommendations.insertOne({
  _id: ObjectId("507f1f77bcf86cd799439015"),
  user_id: "user_12345",
  recommendation_type: "collaborative_filtering",
  algorithm_version: "v2.1",
  generated_at: ISODate("2024-01-15T00:00:00Z"),
  expires_at: ISODate("2024-01-16T00:00:00Z"),
  recommendations: [
    {
      product_id: "prod_67891",
      score: 0.92,
      reason: "similar_users_purchased",
      confidence: 0.85,
    },
    {
      product_id: "prod_67896",
      score: 0.88,
      reason: "content_based",
      confidence: 0.78,
    },
    {
      product_id: "prod_67897",
      score: 0.85,
      reason: "trending_in_category",
      confidence: 0.72,
    },
  ],
  metadata: {
    model_accuracy: 0.78,
    training_data_size: 1000000,
    processing_time_ms: 150,
  },
});

// ===========================================
// COLLECTION: analytics_aggregated
// ===========================================
db.analytics_aggregated.insertOne({
  _id: ObjectId("507f1f77bcf86cd799439016"),
  date: ISODate("2024-01-15T00:00:00Z"),
  metrics: {
    daily: {
      total_views: 125000,
      total_purchases: 1250,
      conversion_rate: 0.01,
      revenue: 187500.0,
      active_users: 8500,
    },
    hourly: [
      {
        hour: 0,
        views: 2100,
        purchases: 21,
        revenue: 3150.0,
      },
      {
        hour: 1,
        views: 1800,
        purchases: 18,
        revenue: 2700.0,
      },
      // ... mais horas
    ],
  },
  categories: {
    eletrônicos: {
      views: 45000,
      purchases: 600,
      revenue: 120000.0,
    },
    livros: {
      views: 35000,
      purchases: 350,
      revenue: 35000.0,
    },
  },
  generated_at: ISODate("2024-01-16T01:00:00Z"),
});

// ===========================================
// ÍNDICES RECOMENDADOS
// ===========================================

// Índices para users
db.users.createIndex({ user_id: 1 });
db.users.createIndex({ "profile.email": 1 });
db.users.createIndex({ "classification.customer_tier": 1 });
db.users.createIndex({ "behavior.last_login": 1 });

// Índice geoespacial para users (criado separadamente para evitar erros)
try {
  db.users.createIndex({ "profile.location.coordinates": "2dsphere" });
  print("Índice geoespacial criado com sucesso");
} catch (e) {
  print("Erro ao criar índice geoespacial: " + e);
}

// Índices para products
db.products.createIndex({ product_id: 1 });
db.products.createIndex({ "basic_info.category": 1 });
db.products.createIndex({ "basic_info.brand": 1 });
db.products.createIndex({ "basic_info.price": 1 });
db.products.createIndex({ "performance.demand_level": 1 });

// Índices para user_interactions
db.user_interactions.createIndex({ user_id: 1, timestamp: -1 });
db.user_interactions.createIndex({ product_id: 1, timestamp: -1 });
db.user_interactions.createIndex({ interaction_type: 1 });
db.user_interactions.createIndex({ session_id: 1 });

// Índices para orders
db.orders.createIndex({ order_id: 1 });
db.orders.createIndex({ user_id: 1, created_at: -1 });
db.orders.createIndex({ status: 1 });
db.orders.createIndex({ created_at: -1 });

// Índices para recommendations
db.recommendations.createIndex({ user_id: 1, generated_at: -1 });
db.recommendations.createIndex({ recommendation_type: 1 });
db.recommendations.createIndex({ expires_at: 1 }, { expireAfterSeconds: 0 });

// Índices para analytics_aggregated
db.analytics_aggregated.createIndex({ date: -1 });
db.analytics_aggregated.createIndex({ generated_at: -1 });
