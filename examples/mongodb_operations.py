"""
Exemplos de Manipulação de Dados no MongoDB
Sistema de Recomendação E-commerce
"""

from pymongo import MongoClient
from datetime import datetime, timedelta
import json

# Conexão com MongoDB
client = MongoClient('mongodb://user:password@host:27017/')
db = client['ecommerce_recommendations']

# ===========================================
# 1. INSERÇÃO DE DADOS
# ===========================================

def insert_user_data():
    """Inserir dados de usuário"""
    user_data = {
        "user_id": "user_67890",
        "profile": {
            "name": "Maria Santos",
            "email": "maria.santos@email.com",
            "age": 28,
            "gender": "F",
            "location": {
                "city": "Rio de Janeiro",
                "state": "RJ",
                "coordinates": [-22.9068, -43.1729]
            },
            "preferences": {
                "categories": ["livros", "casa", "beleza"],
                "price_range": {"min": 30, "max": 300},
                "brands": ["Amazon", "Natura", "Tramontina"]
            }
        },
        "behavior": {
            "total_orders": 8,
            "total_spent": 1200.00,
            "avg_order_value": 150.00,
            "last_login": datetime.now(),
            "device_preference": "desktop",
            "session_frequency": "weekly"
        },
        "classification": {
            "customer_tier": "Regular",
            "risk_level": "low",
            "churn_probability": 0.25,
            "lifetime_value": 1800.00
        },
        "created_at": datetime.now(),
        "updated_at": datetime.now()
    }
    
    result = db.users.insert_one(user_data)
    print(f"Usuário inserido com ID: {result.inserted_id}")
    return result.inserted_id

def insert_product_data():
    """Inserir dados de produto"""
    product_data = {
        "product_id": "prod_54321",
        "basic_info": {
            "name": "Kindle Paperwhite",
            "category": "eletrônicos",
            "subcategory": "e-readers",
            "brand": "Amazon",
            "price": 599.00,
            "description": "E-reader Amazon Kindle Paperwhite 8GB"
        },
        "attributes": {
            "color": ["preto"],
            "storage": ["8GB"],
            "features": ["wifi", "waterproof", "backlight"],
            "dimensions": {
                "weight": 0.182,
                "height": 16.7,
                "width": 11.6,
                "depth": 0.8
            }
        },
        "performance": {
            "views_count": 8500,
            "purchases_count": 156,
            "conversion_rate": 0.018,
            "avg_rating": 4.6,
            "reviews_count": 234,
            "demand_level": "medium"
        },
        "recommendations": {
            "similar_products": ["prod_54322", "prod_54323"],
            "frequently_bought_together": ["prod_54324", "prod_54325"]
        },
        "created_at": datetime.now(),
        "updated_at": datetime.now()
    }
    
    result = db.products.insert_one(product_data)
    print(f"Produto inserido com ID: {result.inserted_id}")
    return result.inserted_id

def insert_interaction_data():
    """Inserir dados de interação"""
    interaction_data = {
        "user_id": "user_67890",
        "product_id": "prod_54321",
        "interaction_type": "add_to_cart",
        "session_id": "sess_xyz789",
        "timestamp": datetime.now(),
        "context": {
            "page": "product_detail",
            "referrer": "recommendation_engine",
            "device": "desktop",
            "location": {
                "city": "Rio de Janeiro",
                "coordinates": [-22.9068, -43.1729]
            }
        },
        "duration": 120,
        "metadata": {
            "search_query": "kindle",
            "filters_applied": ["brand:amazon", "price:500-700"],
            "scroll_depth": 0.6
        }
    }
    
    result = db.user_interactions.insert_one(interaction_data)
    print(f"Interação inserida com ID: {result.inserted_id}")
    return result.inserted_id

# ===========================================
# 2. CONSULTAS (QUERIES)
# ===========================================

def find_users_by_tier(tier="VIP"):
    """Buscar usuários por tier"""
    users = db.users.find(
        {"classification.customer_tier": tier},
        {"user_id": 1, "profile.name": 1, "profile.email": 1, "behavior.total_spent": 1}
    )
    
    print(f"\nUsuários {tier}:")
    for user in users:
        print(f"- {user['profile']['name']} ({user['user_id']}): R$ {user['behavior']['total_spent']}")

def find_products_by_category(category="eletrônicos"):
    """Buscar produtos por categoria"""
    products = db.products.find(
        {"basic_info.category": category},
        {"product_id": 1, "basic_info.name": 1, "basic_info.price": 1, "performance.demand_level": 1}
    ).sort("performance.views_count", -1)
    
    print(f"\nProdutos da categoria {category}:")
    for product in products:
        print(f"- {product['basic_info']['name']}: R$ {product['basic_info']['price']} (Demanda: {product['performance']['demand_level']})")

def find_user_interactions(user_id, days=7):
    """Buscar interações de usuário nos últimos dias"""
    start_date = datetime.now() - timedelta(days=days)
    
    interactions = db.user_interactions.find(
        {
            "user_id": user_id,
            "timestamp": {"$gte": start_date}
        }
    ).sort("timestamp", -1)
    
    print(f"\nInterações de {user_id} nos últimos {days} dias:")
    for interaction in interactions:
        print(f"- {interaction['interaction_type']} em {interaction['product_id']} às {interaction['timestamp']}")

def find_recommendations_for_user(user_id):
    """Buscar recomendações para usuário"""
    recommendations = db.recommendations.find_one(
        {"user_id": user_id},
        sort=[("generated_at", -1)]
    )
    
    if recommendations:
        print(f"\nRecomendações para {user_id}:")
        for rec in recommendations['recommendations']:
            print(f"- Produto {rec['product_id']}: Score {rec['score']} ({rec['reason']})")
    else:
        print(f"Nenhuma recomendação encontrada para {user_id}")

# ===========================================
# 3. ANÁLISE DESCRITIVA (O que aconteceu?)
# ===========================================

def analise_descritiva_usuarios():
    """Análise descritiva dos usuários - O que aconteceu?"""
    print("\n=== ANÁLISE DESCRITIVA - USUÁRIOS ===")
    
    # Estatísticas gerais dos usuários
    pipeline = [
        {"$group": {
            "_id": None,
            "total_usuarios": {"$sum": 1},
            "gasto_total": {"$sum": "$behavior.total_spent"},
            "gasto_medio": {"$avg": "$behavior.total_spent"},
            "pedidos_medio": {"$avg": "$behavior.total_orders"},
            "engajamento_medio": {"$avg": "$behavior.engagement_score"},
            "churn_medio": {"$avg": "$classification.churn_probability"}
        }}
    ]
    
    results = db.users.aggregate(pipeline)
    for result in results:
        print(f"📊 ESTATÍSTICAS GERAIS:")
        print(f"   - Total de usuários: {result['total_usuarios']}")
        print(f"   - Gasto total: R$ {result['gasto_total']:.2f}")
        print(f"   - Gasto médio por usuário: R$ {result['gasto_medio']:.2f}")
        print(f"   - Pedidos médios por usuário: {result['pedidos_medio']:.1f}")
        print(f"   - Engajamento médio: {result['engajamento_medio']:.3f}")
        print(f"   - Probabilidade média de churn: {result['churn_medio']:.3f}")
    
    # Análise por tier
    pipeline_tier = [
        {"$group": {
            "_id": "$profile.tier",
            "total_usuarios": {"$sum": 1},
            "gasto_medio": {"$avg": "$behavior.total_spent"},
            "pedidos_medio": {"$avg": "$behavior.total_orders"},
            "engajamento_medio": {"$avg": "$behavior.engagement_score"}
        }},
        {"$sort": {"gasto_medio": -1}}
    ]
    
    results_tier = db.users.aggregate(pipeline_tier)
    print(f"\n📊 ANÁLISE POR TIER:")
    for result in results_tier:
        tier_name = result['_id'] if result['_id'] else 'N/A'
        gasto_medio = result['gasto_medio'] if result['gasto_medio'] is not None else 0
        pedidos_medio = result['pedidos_medio'] if result['pedidos_medio'] is not None else 0
        engajamento_medio = result['engajamento_medio'] if result['engajamento_medio'] is not None else 0
        print(f"   - {tier_name.upper()}:")
        print(f"     * Usuários: {result['total_usuarios']}")
        print(f"     * Gasto médio: R$ {gasto_medio:.2f}")
        print(f"     * Pedidos médios: {pedidos_medio:.1f}")
        print(f"     * Engajamento: {engajamento_medio:.3f}")
    
    # Análise por dispositivo preferido
    pipeline_device = [
        {"$group": {
            "_id": "$profile.preferred_device",
            "total_usuarios": {"$sum": 1},
            "gasto_medio": {"$avg": "$behavior.total_spent"},
            "engajamento_medio": {"$avg": "$behavior.engagement_score"}
        }},
        {"$sort": {"total_usuarios": -1}}
    ]
    
    results_device = db.users.aggregate(pipeline_device)
    print(f"\n📊 ANÁLISE POR DISPOSITIVO:")
    for result in results_device:
        device_name = result['_id'] if result['_id'] else 'N/A'
        gasto_medio = result['gasto_medio'] if result['gasto_medio'] is not None else 0
        engajamento_medio = result['engajamento_medio'] if result['engajamento_medio'] is not None else 0
        print(f"   - {device_name.upper()}:")
        print(f"     * Usuários: {result['total_usuarios']}")
        print(f"     * Gasto médio: R$ {gasto_medio:.2f}")
        print(f"     * Engajamento: {engajamento_medio:.3f}")

def analise_descritiva_produtos():
    """Análise descritiva dos produtos - O que aconteceu?"""
    print("\n=== ANÁLISE DESCRITIVA - PRODUTOS ===")
    
    # Estatísticas gerais dos produtos
    pipeline = [
        {"$group": {
            "_id": None,
            "total_produtos": {"$sum": 1},
            "preco_medio": {"$avg": "$base_price"},
            "preco_min": {"$min": "$base_price"},
            "preco_max": {"$max": "$base_price"},
            "rating_medio": {"$avg": "$rating.average"},
            "produtos_disponiveis": {"$sum": {"$cond": ["$stock.is_available", 1, 0]}}
        }}
    ]
    
    results = db.products.aggregate(pipeline)
    for result in results:
        print(f"📊 ESTATÍSTICAS GERAIS:")
        print(f"   - Total de produtos: {result['total_produtos']}")
        print(f"   - Preço médio: R$ {result['preco_medio']:.2f}")
        print(f"   - Preço mínimo: R$ {result['preco_min']:.2f}")
        print(f"   - Preço máximo: R$ {result['preco_max']:.2f}")
        print(f"   - Rating médio: {result['rating_medio']:.1f}")
        print(f"   - Produtos disponíveis: {result['produtos_disponiveis']}")
    
    # Análise por categoria
    pipeline_cat = [
        {"$group": {
            "_id": "$category",
            "total_produtos": {"$sum": 1},
            "preco_medio": {"$avg": "$base_price"},
            "rating_medio": {"$avg": "$rating.average"},
            "produtos_disponiveis": {"$sum": {"$cond": ["$stock.is_available", 1, 0]}}
        }},
        {"$sort": {"total_produtos": -1}}
    ]
    
    results_cat = db.products.aggregate(pipeline_cat)
    print(f"\n📊 ANÁLISE POR CATEGORIA:")
    for result in results_cat:
        category_name = result['_id'] if result['_id'] else 'N/A'
        preco_medio = result['preco_medio'] if result['preco_medio'] is not None else 0
        rating_medio = result['rating_medio'] if result['rating_medio'] is not None else 0
        disponibilidade = (result['produtos_disponiveis'] / result['total_produtos'] * 100) if result['total_produtos'] > 0 else 0
        print(f"   - {category_name.upper()}:")
        print(f"     * Produtos: {result['total_produtos']}")
        print(f"     * Preço médio: R$ {preco_medio:.2f}")
        print(f"     * Rating médio: {rating_medio:.1f}")
        print(f"     * Disponibilidade: {disponibilidade:.1f}%")
    
    # Análise por marca
    pipeline_brand = [
        {"$group": {
            "_id": "$brand",
            "total_produtos": {"$sum": 1},
            "preco_medio": {"$avg": "$base_price"},
            "rating_medio": {"$avg": "$rating.average"}
        }},
        {"$sort": {"total_produtos": -1}},
        {"$limit": 10}
    ]
    
    results_brand = db.products.aggregate(pipeline_brand)
    print(f"\n📊 TOP 10 MARCAS:")
    for result in results_brand:
        brand_name = result['_id'] if result['_id'] else 'N/A'
        preco_medio = result['preco_medio'] if result['preco_medio'] is not None else 0
        rating_medio = result['rating_medio'] if result['rating_medio'] is not None else 0
        print(f"   - {brand_name}:")
        print(f"     * Produtos: {result['total_produtos']}")
        print(f"     * Preço médio: R$ {preco_medio:.2f}")
        print(f"     * Rating médio: {rating_medio:.1f}")

# ===========================================
# 4. ANÁLISE DIAGNÓSTICA (Por que aconteceu?)
# ===========================================

def analise_diagnostica_churn():
    """Análise diagnóstica do churn - Por que aconteceu?"""
    print("\n=== ANÁLISE DIAGNÓSTICA - CHURN ===")
    
    # Análise de fatores que influenciam churn por tier
    pipeline_tier = [
        {"$group": {
            "_id": "$profile.tier",
            "total_usuarios": {"$sum": 1},
            "churn_medio": {"$avg": "$classification.churn_probability"},
            "gasto_medio": {"$avg": "$behavior.total_spent"},
            "pedidos_medio": {"$avg": "$behavior.total_orders"},
            "engajamento_medio": {"$avg": "$behavior.engagement_score"}
        }},
        {"$sort": {"churn_medio": -1}}
    ]
    
    results_tier = db.users.aggregate(pipeline_tier)
    print("🔍 CHURN POR TIER:")
    for result in results_tier:
        tier_name = result['_id'] if result['_id'] else 'N/A'
        churn_medio = result['churn_medio'] if result['churn_medio'] is not None else 0
        gasto_medio = result['gasto_medio'] if result['gasto_medio'] is not None else 0
        pedidos_medio = result['pedidos_medio'] if result['pedidos_medio'] is not None else 0
        engajamento_medio = result['engajamento_medio'] if result['engajamento_medio'] is not None else 0
        print(f"   - {tier_name.upper()}:")
        print(f"     * Usuários: {result['total_usuarios']}")
        print(f"     * Churn médio: {churn_medio:.3f}")
        print(f"     * Gasto médio: R$ {gasto_medio:.2f}")
        print(f"     * Pedidos médios: {pedidos_medio:.1f}")
        print(f"     * Engajamento: {engajamento_medio:.3f}")
    
    # Análise por dispositivo preferido
    pipeline_device = [
        {"$group": {
            "_id": "$profile.preferred_device",
            "total_usuarios": {"$sum": 1},
            "churn_medio": {"$avg": "$classification.churn_probability"},
            "gasto_medio": {"$avg": "$behavior.total_spent"},
            "engajamento_medio": {"$avg": "$behavior.engagement_score"}
        }},
        {"$sort": {"churn_medio": -1}}
    ]
    
    results_device = db.users.aggregate(pipeline_device)
    print(f"\n🔍 CHURN POR DISPOSITIVO:")
    for result in results_device:
        device_name = result['_id'] if result['_id'] else 'N/A'
        churn_medio = result['churn_medio'] if result['churn_medio'] is not None else 0
        gasto_medio = result['gasto_medio'] if result['gasto_medio'] is not None else 0
        engajamento_medio = result['engajamento_medio'] if result['engajamento_medio'] is not None else 0
        print(f"   - {device_name.upper()}:")
        print(f"     * Usuários: {result['total_usuarios']}")
        print(f"     * Churn médio: {churn_medio:.3f}")
        print(f"     * Gasto médio: R$ {gasto_medio:.2f}")
        print(f"     * Engajamento: {engajamento_medio:.3f}")
    
    # Análise por método de pagamento
    pipeline_payment = [
        {"$group": {
            "_id": "$behavior.preferred_payment_method",
            "total_usuarios": {"$sum": 1},
            "churn_medio": {"$avg": "$classification.churn_probability"},
            "gasto_medio": {"$avg": "$behavior.total_spent"}
        }},
        {"$sort": {"churn_medio": -1}}
    ]
    
    results_payment = db.users.aggregate(pipeline_payment)
    print(f"\n🔍 CHURN POR MÉTODO DE PAGAMENTO:")
    for result in results_payment:
        payment_name = result['_id'] if result['_id'] else 'N/A'
        churn_medio = result['churn_medio'] if result['churn_medio'] is not None else 0
        gasto_medio = result['gasto_medio'] if result['gasto_medio'] is not None else 0
        print(f"   - {payment_name.upper()}:")
        print(f"     * Usuários: {result['total_usuarios']}")
        print(f"     * Churn médio: {churn_medio:.3f}")
        print(f"     * Gasto médio: R$ {gasto_medio:.2f}")

# ===========================================
# 5. ANÁLISE PREDITIVA (O que vai acontecer?)
# ===========================================

def analise_preditiva_churn():
    """Análise preditiva de churn - O que vai acontecer?"""
    print("\n=== ANÁLISE PREDITIVA - CHURN ===")
    
    # Predição de churn baseada em características
    pipeline = [
        {"$project": {
            "user_id": 1,
            "nome": "$name",
            "tier": "$profile.tier",
            "churn_probability": "$classification.churn_probability",
            "total_spent": "$behavior.total_spent",
            "total_orders": "$behavior.total_orders",
            "engagement_score": "$behavior.engagement_score",
            "days_since_login": {
                "$divide": [
                    {"$subtract": [datetime.now(), "$behavior.last_login"]},
                    86400000  # milissegundos em um dia
                ]
            },
            "risk_score": {
                "$add": [
                    {"$multiply": ["$classification.churn_probability", 0.4]},
                    {"$multiply": [{"$divide": [{"$subtract": [datetime.now(), "$behavior.last_login"]}, 86400000]}, 0.3]},
                    {"$multiply": [{"$cond": [{"$eq": ["$behavior.total_orders", 0]}, 0.3, 0]}, 0.3]}
                ]
            }
        }},
        {"$sort": {"risk_score": -1}},
        {"$limit": 10}
    ]
    
    results = db.users.aggregate(pipeline)
    print("🔮 PREDIÇÃO DE CHURN (Top 10 Risco):")
    for result in results:
        nome = result.get('nome', 'N/A')
        user_id = result.get('user_id', 'N/A')
        tier = result.get('tier', 'N/A')
        churn_probability = result.get('churn_probability', 0) or 0
        risk_score = result.get('risk_score', 0) or 0
        days_since_login = result.get('days_since_login', 0) or 0
        total_spent = result.get('total_spent', 0) or 0
        engagement_score = result.get('engagement_score', 0) or 0
        
        print(f"   - {nome} ({user_id})")
        print(f"     * Tier: {tier}")
        print(f"     * Probabilidade atual: {churn_probability:.3f}")
        print(f"     * Score de risco: {risk_score:.3f}")
        print(f"     * Dias sem login: {days_since_login:.0f}")
        print(f"     * Total gasto: R$ {total_spent:.2f}")
        print(f"     * Engajamento: {engagement_score:.3f}")
    
    # Análise de segmentação de risco
    pipeline_segment = [
        {"$project": {
            "user_id": 1,
            "tier": "$profile.tier",
            "churn_probability": "$classification.churn_probability",
            "total_spent": "$behavior.total_spent",
            "engagement_score": "$behavior.engagement_score",
            "risk_segment": {
                "$cond": [
                    {"$gte": ["$classification.churn_probability", 0.7]}, "Alto Risco",
                    {"$cond": [
                        {"$gte": ["$classification.churn_probability", 0.4]}, "Médio Risco",
                        "Baixo Risco"
                    ]}
                ]
            }
        }},
        {"$group": {
            "_id": "$risk_segment",
            "total_usuarios": {"$sum": 1},
            "churn_medio": {"$avg": "$churn_probability"},
            "gasto_medio": {"$avg": "$total_spent"},
            "engajamento_medio": {"$avg": "$engagement_score"}
        }},
        {"$sort": {"churn_medio": -1}}
    ]
    
    results_segment = db.users.aggregate(pipeline_segment)
    print(f"\n🔮 SEGMENTAÇÃO DE RISCO:")
    for result in results_segment:
        segment_name = result['_id'] if result['_id'] else 'N/A'
        churn_medio = result['churn_medio'] if result['churn_medio'] is not None else 0
        gasto_medio = result['gasto_medio'] if result['gasto_medio'] is not None else 0
        engajamento_medio = result['engajamento_medio'] if result['engajamento_medio'] is not None else 0
        print(f"   - {segment_name}:")
        print(f"     * Usuários: {result['total_usuarios']}")
        print(f"     * Churn médio: {churn_medio:.3f}")
        print(f"     * Gasto médio: R$ {gasto_medio:.2f}")
        print(f"     * Engajamento: {engajamento_medio:.3f}")

def analise_preditiva_demanda():
    """Análise preditiva de demanda - O que vai acontecer?"""
    print("\n=== ANÁLISE PREDITIVA - DEMANDA ===")
    
    # Predição de demanda baseada em tendências
    pipeline = [
        {"$project": {
            "product_id": 1,
            "nome": "$name",
            "categoria": "$category",
            "marca": "$brand",
            "preco": "$base_price",
            "rating": "$rating.average",
            "reviews_count": "$rating.count",
            "stock_quantity": "$stock.quantity",
            "is_available": "$stock.is_available",
            "predicted_demand": {
                "$multiply": [
                    "$rating.count",
                    {"$add": [1, {"$multiply": ["$rating.average", 0.2]}]}
                ]
            }
        }},
        {"$sort": {"predicted_demand": -1}},
        {"$limit": 10}
    ]
    
    results = db.products.aggregate(pipeline)
    print("🔮 PREDIÇÃO DE DEMANDA (Top 10 Produtos):")
    for result in results:
        nome = result.get('nome', 'N/A')
        categoria = result.get('categoria', 'N/A')
        marca = result.get('marca', 'N/A')
        preco = result.get('preco', 0) or 0
        rating = result.get('rating', 0) or 0
        reviews_count = result.get('reviews_count', 0) or 0
        stock_quantity = result.get('stock_quantity', 0) or 0
        predicted_demand = result.get('predicted_demand', 0) or 0
        is_available = result.get('is_available', False)
        
        print(f"   - {nome}")
        print(f"     * Categoria: {categoria}")
        print(f"     * Marca: {marca}")
        print(f"     * Preço: R$ {preco:.2f}")
        print(f"     * Rating: {rating:.1f} ({reviews_count} reviews)")
        print(f"     * Estoque: {stock_quantity}")
        print(f"     * Demanda prevista: {predicted_demand:.0f}")
        print(f"     * Disponível: {'Sim' if is_available else 'Não'}")
    
    # Análise de demanda por categoria
    pipeline_cat = [
        {"$group": {
            "_id": "$category",
            "total_produtos": {"$sum": 1},
            "demanda_media": {"$avg": {"$multiply": ["$rating.count", {"$add": [1, {"$multiply": ["$rating.average", 0.2]}]}]}},
            "preco_medio": {"$avg": "$base_price"},
            "rating_medio": {"$avg": "$rating.average"}
        }},
        {"$sort": {"demanda_media": -1}}
    ]
    
    results_cat = db.products.aggregate(pipeline_cat)
    print(f"\n🔮 DEMANDA POR CATEGORIA:")
    for result in results_cat:
        category_name = result['_id'] if result['_id'] else 'N/A'
        demanda_media = result['demanda_media'] if result['demanda_media'] is not None else 0
        preco_medio = result['preco_medio'] if result['preco_medio'] is not None else 0
        rating_medio = result['rating_medio'] if result['rating_medio'] is not None else 0
        print(f"   - {category_name.upper()}:")
        print(f"     * Produtos: {result['total_produtos']}")
        print(f"     * Demanda média: {demanda_media:.0f}")
        print(f"     * Preço médio: R$ {preco_medio:.2f}")
        print(f"     * Rating médio: {rating_medio:.1f}")
    
    # Análise de produtos com baixo estoque
    pipeline_stock = [
        {"$match": {
            "stock.quantity": {"$lt": 10},
            "stock.is_available": True
        }},
        {"$project": {
            "product_id": 1,
            "nome": "$name",
            "categoria": "$category",
            "stock_quantity": "$stock.quantity",
            "preco": "$base_price",
            "rating": "$rating.average"
        }},
        {"$sort": {"stock_quantity": 1}},
        {"$limit": 10}
    ]
    
    results_stock = db.products.aggregate(pipeline_stock)
    print(f"\n🔮 PRODUTOS COM BAIXO ESTOQUE:")
    for result in results_stock:
        print(f"   - {result['nome']}")
        print(f"     * Categoria: {result['categoria']}")
        print(f"     * Estoque: {result['stock_quantity']}")
        print(f"     * Preço: R$ {result['preco']:.2f}")
        print(f"     * Rating: {result['rating']:.1f}")

def analise_preditiva_lifetime_value():
    """Análise preditiva de Lifetime Value - O que vai acontecer?"""
    print("\n=== ANÁLISE PREDITIVA - LIFETIME VALUE ===")
    
    # Predição de LTV baseada em comportamento
    pipeline = [
        {"$project": {
            "user_id": 1,
            "nome": "$name",
            "tier": "$profile.tier",
            "total_spent": "$behavior.total_spent",
            "total_orders": "$behavior.total_orders",
            "engagement_score": "$behavior.engagement_score",
            "churn_probability": "$classification.churn_probability",
            "predicted_ltv": {
                "$multiply": [
                    "$behavior.total_spent",
                    {"$add": [
                        1,
                        {"$multiply": ["$behavior.engagement_score", 0.5]},
                        {"$multiply": [{"$subtract": [1, "$classification.churn_probability"]}, 0.3]}
                    ]}
                ]
            }
        }},
        {"$sort": {"predicted_ltv": -1}},
        {"$limit": 10}
    ]
    
    results = db.users.aggregate(pipeline)
    print("🔮 PREDIÇÃO DE LIFETIME VALUE (Top 10):")
    for result in results:
        nome = result.get('nome', 'N/A')
        user_id = result.get('user_id', 'N/A')
        tier = result.get('tier', 'N/A')
        total_spent = result.get('total_spent', 0) or 0
        total_orders = result.get('total_orders', 0) or 0
        engagement_score = result.get('engagement_score', 0) or 0
        predicted_ltv = result.get('predicted_ltv', 0) or 0
        churn_probability = result.get('churn_probability', 0) or 0
        
        print(f"   - {nome} ({user_id})")
        print(f"     * Tier: {tier}")
        print(f"     * Gasto atual: R$ {total_spent:.2f}")
        print(f"     * Pedidos: {total_orders}")
        print(f"     * Engajamento: {engagement_score:.3f}")
        print(f"     * LTV previsto: R$ {predicted_ltv:.2f}")
        print(f"     * Churn: {churn_probability:.3f}")
    
    # Análise de LTV por tier
    pipeline_tier = [
        {"$project": {
            "tier": "$profile.tier",
            "total_spent": "$behavior.total_spent",
            "engagement_score": "$behavior.engagement_score",
            "churn_probability": "$classification.churn_probability",
            "predicted_ltv": {
                "$multiply": [
                    "$behavior.total_spent",
                    {"$add": [
                        1,
                        {"$multiply": ["$behavior.engagement_score", 0.5]},
                        {"$multiply": [{"$subtract": [1, "$classification.churn_probability"]}, 0.3]}
                    ]}
                ]
            }
        }},
        {"$group": {
            "_id": "$tier",
            "total_usuarios": {"$sum": 1},
            "ltv_medio": {"$avg": "$predicted_ltv"},
            "gasto_medio": {"$avg": "$total_spent"},
            "engajamento_medio": {"$avg": "$engagement_score"},
            "churn_medio": {"$avg": "$churn_probability"}
        }},
        {"$sort": {"ltv_medio": -1}}
    ]
    
    results_tier = db.users.aggregate(pipeline_tier)
    print(f"\n🔮 LTV POR TIER:")
    for result in results_tier:
        tier_name = result['_id'] if result['_id'] else 'N/A'
        ltv_medio = result['ltv_medio'] if result['ltv_medio'] is not None else 0
        gasto_medio = result['gasto_medio'] if result['gasto_medio'] is not None else 0
        engajamento_medio = result['engajamento_medio'] if result['engajamento_medio'] is not None else 0
        churn_medio = result['churn_medio'] if result['churn_medio'] is not None else 0
        print(f"   - {tier_name.upper()}:")
        print(f"     * Usuários: {result['total_usuarios']}")
        print(f"     * LTV médio: R$ {ltv_medio:.2f}")
        print(f"     * Gasto médio: R$ {gasto_medio:.2f}")
        print(f"     * Engajamento: {engajamento_medio:.3f}")
        print(f"     * Churn: {churn_medio:.3f}")

# ===========================================
# 6. AGREGAÇÕES (AGGREGATIONS)
# ===========================================

def get_top_products_by_rating():
    """Top 10 produtos com melhor rating"""
    pipeline = [
        {"$match": {"rating.count": {"$gte": 10}}},  # Pelo menos 10 reviews
        {"$sort": {"rating.average": -1}},
        {"$limit": 10},
        {"$project": {
            "product_id": 1,
            "name": "$name",
            "category": "$category",
            "brand": "$brand",
            "rating": "$rating.average",
            "reviews_count": "$rating.count",
            "price": "$base_price"
        }}
    ]
    
    results = db.products.aggregate(pipeline)
    
    print("\nTop 10 produtos com melhor rating:")
    for product in results:
        name = product.get('name', 'N/A')
        brand = product.get('brand', 'N/A')
        rating = product.get('rating', 0)
        reviews_count = product.get('reviews_count', 0)
        price = product.get('price', 0)
        print(f"- {name} ({brand}): {rating:.1f} ⭐ ({reviews_count} reviews) - R$ {price:.2f}")

def get_user_behavior_analysis():
    """Análise de comportamento dos usuários"""
    pipeline = [
        {"$group": {
            "_id": "$profile.tier",
            "total_users": {"$sum": 1},
            "avg_spent": {"$avg": "$behavior.total_spent"},
            "avg_orders": {"$avg": "$behavior.total_orders"},
            "avg_engagement": {"$avg": "$behavior.engagement_score"},
            "avg_churn_prob": {"$avg": "$classification.churn_probability"}
        }},
        {"$sort": {"avg_spent": -1}}
    ]
    
    results = db.users.aggregate(pipeline)
    
    print("\nAnálise por tier de cliente:")
    for result in results:
        tier_name = result['_id'] if result['_id'] else 'N/A'
        avg_spent = result['avg_spent'] if result['avg_spent'] is not None else 0
        avg_orders = result['avg_orders'] if result['avg_orders'] is not None else 0
        avg_engagement = result['avg_engagement'] if result['avg_engagement'] is not None else 0
        avg_churn_prob = result['avg_churn_prob'] if result['avg_churn_prob'] is not None else 0
        print(f"- {tier_name.upper()}: {result['total_users']} usuários, "
              f"Gasto médio: R$ {avg_spent:.2f}, "
              f"Pedidos médios: {avg_orders:.1f}, "
              f"Engajamento: {avg_engagement:.3f}, "
              f"Churn médio: {avg_churn_prob:.3f}")

def get_interaction_patterns():
    """Padrões de interação por tipo"""
    pipeline = [
        {"$group": {
            "_id": "$interaction_type",
            "count": {"$sum": 1},
            "avg_duration": {"$avg": "$duration"},
            "unique_users": {"$addToSet": "$user_id"}
        }},
        {"$project": {
            "interaction_type": "$_id",
            "count": 1,
            "avg_duration": 1,
            "unique_users_count": {"$size": "$unique_users"}
        }},
        {"$sort": {"count": -1}}
    ]
    
    results = db.user_interactions.aggregate(pipeline)
    
    print("\nPadrões de interação:")
    for result in results:
        interaction_type = result.get('interaction_type', 'N/A')
        count = result.get('count', 0)
        avg_duration = result.get('avg_duration', 0)
        unique_users_count = result.get('unique_users_count', 0)
        print(f"- {interaction_type}: {count} interações, "
              f"Duração média: {avg_duration:.1f}s, "
              f"Usuários únicos: {unique_users_count}")

# ===========================================
# 4. ATUALIZAÇÕES (UPDATES)
# ===========================================

def update_user_classification(user_id, new_tier, new_churn_prob):
    """Atualizar classificação de usuário"""
    result = db.users.update_one(
        {"user_id": user_id},
        {
            "$set": {
                "classification.customer_tier": new_tier,
                "classification.churn_probability": new_churn_prob,
                "updated_at": datetime.now()
            }
        }
    )
    
    if result.modified_count > 0:
        print(f"Classificação atualizada para usuário {user_id}")
    else:
        print(f"Usuário {user_id} não encontrado")

def update_product_performance(product_id, views_increment=1):
    """Atualizar performance de produto"""
    result = db.products.update_one(
        {"product_id": product_id},
        {
            "$inc": {"performance.views_count": views_increment},
            "$set": {"updated_at": datetime.now()}
        }
    )
    
    if result.modified_count > 0:
        print(f"Performance atualizada para produto {product_id}")
    else:
        print(f"Produto {product_id} não encontrado")

def add_user_interaction(user_id, product_id, interaction_type):
    """Adicionar nova interação"""
    interaction = {
        "user_id": user_id,
        "product_id": product_id,
        "interaction_type": interaction_type,
        "session_id": f"sess_{datetime.now().strftime('%Y%m%d%H%M%S')}",
        "timestamp": datetime.now(),
        "context": {
            "page": "product_detail",
            "device": "mobile"
        },
        "duration": 30
    }
    
    result = db.user_interactions.insert_one(interaction)
    print(f"Nova interação inserida: {interaction_type} para {user_id}")

# ===========================================
# 5. CONSULTAS GEOESPACIAIS
# ===========================================

def find_users_near_location(lat, lon, max_distance_km=50):
    """Buscar usuários próximos a uma localização"""
    try:
        # Criar índice geoespacial se não existir
        try:
            db.users.create_index([("profile.location.coordinates", "2dsphere")])
            print("Índice geoespacial criado com sucesso")
        except Exception as e:
            print(f"Índice já existe ou erro: {e}")
        
        users = db.users.find({
            "profile.location.coordinates": {
                "$near": {
                    "$geometry": {
                        "type": "Point",
                        "coordinates": [lon, lat]
                    },
                    "$maxDistance": max_distance_km * 1000  # metros
                }
            }
        })
        
        print(f"\nUsuários próximos a ({lat}, {lon}) em {max_distance_km}km:")
        user_count = 0
        for user in users:
            coords = user['profile']['location']['coordinates']
            print(f"- {user['profile']['name']} em {user['profile']['location']['city']} ({coords[0]}, {coords[1]})")
            user_count += 1
        
        if user_count == 0:
            print("Nenhum usuário encontrado na área especificada")
            
    except Exception as e:
        print(f"Erro na consulta geoespacial: {e}")
        print("Tentando consulta alternativa...")
        
        # Consulta alternativa sem índice geoespacial
        users = db.users.find({
            "profile.location.coordinates": {"$exists": True}
        })
        
        print(f"\nUsuários com localização cadastrada:")
        for user in users:
            if 'profile' in user and 'location' in user['profile'] and 'coordinates' in user['profile']['location']:
                coords = user['profile']['location']['coordinates']
                city = user['profile']['location'].get('city', 'N/A')
                print(f"- {user['profile']['name']} em {city} ({coords[0]}, {coords[1]})")

# ===========================================
# 6. CONSULTAS COM ÍNDICES DE TEXTO
# ===========================================

def search_products_by_text(search_term):
    """Buscar produtos por texto"""
    # Criar índice de texto se não existir
    try:
        db.products.create_index([("basic_info.name", "text"), ("basic_info.description", "text")])
    except:
        pass  # Índice já existe
    
    products = db.products.find(
        {"$text": {"$search": search_term}},
        {"score": {"$meta": "textScore"}}
    ).sort([("score", {"$meta": "textScore"})])
    
    print(f"\nProdutos encontrados para '{search_term}':")
    for product in products:
        print(f"- {product['basic_info']['name']} (Score: {product['score']:.2f})")

# ===========================================
# 7. EXEMPLO DE USO COMPLETO
# ===========================================

def run_example_operations():
    """Executar exemplos de operações"""
    print("=== EXEMPLOS DE MANIPULAÇÃO DE DADOS NO MONGODB ===\n")
    
    # 1. Inserir dados
    print("1. Inserindo dados...")
    user_id = insert_user_data()
    product_id = insert_product_data()
    interaction_id = insert_interaction_data()
    
    # 2. Consultas básicas
    print("\n2. Consultas básicas...")
    find_users_by_tier("VIP")
    find_products_by_category("eletrônicos")
    find_user_interactions("user_67890", 7)
    find_recommendations_for_user("user_67890")
    
    # 3. Análise Descritiva
    print("\n3. Análise Descritiva...")
    analise_descritiva_usuarios()
    analise_descritiva_produtos()
    
    # 4. Análise Diagnóstica
    print("\n4. Análise Diagnóstica...")
    analise_diagnostica_churn()
    
    # 5. Análise Preditiva
    print("\n5. Análise Preditiva...")
    analise_preditiva_churn()
    analise_preditiva_demanda()
    analise_preditiva_lifetime_value()
    
    # 6. Agregações
    print("\n6. Agregações...")
    get_top_products_by_rating()
    get_user_behavior_analysis()
    get_interaction_patterns()
    
    # 7. Atualizações
    print("\n7. Atualizações...")
    update_user_classification("user_67890", "VIP", 0.10)
    update_product_performance("prod_54321", 5)
    add_user_interaction("user_67890", "prod_54321", "purchase")
    
    # 8. Consultas geoespaciais
    print("\n8. Consultas geoespaciais...")
    find_users_near_location(-22.9068, -43.1729, 100)  # Rio de Janeiro
    
    # 9. Busca por texto
    print("\n9. Busca por texto...")
    search_products_by_text("iphone")
    
    print("\n=== OPERAÇÕES CONCLUÍDAS ===")

if __name__ == "__main__":
    run_example_operations()
