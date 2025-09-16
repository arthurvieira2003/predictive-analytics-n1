#!/usr/bin/env python3
"""
Script para popular o MongoDB com dados ricos e realistas
para análises de sistema de recomendação e-commerce
"""

import pymongo
from datetime import datetime, timedelta
import random
import json
from faker import Faker
import uuid

# Configuração do MongoDB (mesma do mongodb_operations.py)
MONGO_URI = 'mongodb://user:password@host:27017/'
DATABASE_NAME = 'ecommerce_recommendations'

# Inicializar Faker para dados realistas
fake = Faker('pt_BR')

def get_database():
    """Conectar ao MongoDB (mesma configuração do mongodb_operations.py)"""
    try:
        # Usar a mesma URI de conexão que funciona no mongodb_operations.py
        client = pymongo.MongoClient(MONGO_URI)
        
        # Testar conexão
        client.admin.command('ping')
        print("✅ Conexão com MongoDB estabelecida com sucesso!")
        
        return client[DATABASE_NAME]
        
    except pymongo.errors.ServerSelectionTimeoutError:
        print("❌ Erro: Não foi possível conectar ao MongoDB.")
        print("   Verifique se o MongoDB está rodando e acessível.")
        raise
    except pymongo.errors.OperationFailure as e:
        print(f"❌ Erro de autenticação: {e}")
        print("   Verifique as credenciais de usuário e senha.")
        raise
    except Exception as e:
        print(f"❌ Erro inesperado: {e}")
        raise

def clear_collections(db):
    """Limpar todas as collections existentes"""
    collections = ['users', 'products', 'user_interactions', 'orders', 'recommendations', 'analytics']
    for collection_name in collections:
        if collection_name in db.list_collection_names():
            db[collection_name].drop()
            print(f"✅ Collection '{collection_name}' limpa")

def create_users(db, num_users=1000):
    """Criar usuários com perfis realistas"""
    print(f"\n👥 Criando {num_users} usuários...")
    
    users = []
    tiers = ['bronze', 'silver', 'gold', 'platinum']
    devices = ['mobile', 'desktop', 'tablet']
    
    for i in range(num_users):
        # Dados básicos
        user_id = f"user_{i+1:05d}"
        name = fake.name()
        email = fake.email()
        phone = fake.phone_number()
        
        # Data de nascimento (18-80 anos) - converter para datetime
        birth_date = fake.date_of_birth(minimum_age=18, maximum_age=80)
        birth_date = datetime.combine(birth_date, datetime.min.time())
        
        # Localização realista no Brasil - converter Decimal para float
        city = fake.city()
        state = fake.state()
        coordinates = [float(fake.longitude()), float(fake.latitude())]
        
        # Perfil comportamental
        tier = random.choices(tiers, weights=[40, 30, 20, 10])[0]
        preferred_device = random.choices(devices, weights=[60, 30, 10])[0]
        
        # Preferências de categoria
        categories = ['electronics', 'clothing', 'home', 'books', 'sports', 'beauty']
        preferred_categories = random.sample(categories, random.randint(1, 3))
        
        # Histórico de compras
        total_orders = random.randint(0, 50)
        total_spent = round(random.uniform(0, 10000), 2)
        
        # Score de engajamento
        engagement_score = round(random.uniform(0.1, 1.0), 3)
        
        user = {
            "_id": user_id,
            "name": name,
            "email": email,
            "phone": phone,
            "birth_date": birth_date,
            "profile": {
                "tier": tier,
                "preferred_device": preferred_device,
                "preferred_categories": preferred_categories,
                "location": {
                    "city": city,
                    "state": state,
                    "coordinates": coordinates
                }
            },
            "behavior": {
                "total_orders": total_orders,
                "total_spent": total_spent,
                "engagement_score": engagement_score,
                "last_login": fake.date_time_between(start_date='-30d', end_date='now'),
                "preferred_payment_method": random.choice(['credit_card', 'pix', 'boleto', 'debit_card'])
            },
            "created_at": fake.date_time_between(start_date='-2y', end_date='-1d'),
            "updated_at": datetime.now()
        }
        
        users.append(user)
    
    # Inserir usuários em lotes
    db.users.insert_many(users)
    print(f"✅ {len(users)} usuários criados")

def create_products(db, num_products=500):
    """Criar produtos com dados realistas"""
    print(f"\n🛍️ Criando {num_products} produtos...")
    
    products = []
    categories = ['electronics', 'clothing', 'home', 'books', 'sports', 'beauty']
    brands = ['Samsung', 'Apple', 'Nike', 'Adidas', 'Sony', 'LG', 'Philips', 'Canon', 'Dell', 'HP']
    
    for i in range(num_products):
        product_id = f"prod_{i+1:05d}"
        category = random.choice(categories)
        brand = random.choice(brands)
        
        # Nome do produto baseado na categoria
        if category == 'electronics':
            name = f"{brand} {fake.word().title()} {random.choice(['Pro', 'Max', 'Ultra', 'Plus'])}"
        elif category == 'clothing':
            name = f"{brand} {fake.word().title()} {random.choice(['T-Shirt', 'Jeans', 'Sweater', 'Jacket'])}"
        elif category == 'home':
            name = f"{brand} {fake.word().title()} {random.choice(['Chair', 'Table', 'Lamp', 'Vase'])}"
        else:
            name = f"{brand} {fake.word().title()} {fake.word().title()}"
        
        # Preços realistas por categoria
        if category == 'electronics':
            base_price = round(random.uniform(100, 5000), 2)
        elif category == 'clothing':
            base_price = round(random.uniform(20, 500), 2)
        elif category == 'home':
            base_price = round(random.uniform(50, 2000), 2)
        else:
            base_price = round(random.uniform(10, 300), 2)
        
        # Estoque e disponibilidade
        stock_quantity = random.randint(0, 1000)
        is_available = stock_quantity > 0
        
        # Avaliações e popularidade
        rating = round(random.uniform(2.0, 5.0), 1)
        review_count = random.randint(0, 500)
        
        # Tags e características
        tags = [category, brand.lower(), fake.word(), fake.word()]
        features = {
            "color": random.choice(['black', 'white', 'red', 'blue', 'green', 'yellow']),
            "size": random.choice(['S', 'M', 'L', 'XL', 'XXL']) if category == 'clothing' else None,
            "material": random.choice(['cotton', 'polyester', 'leather', 'metal', 'plastic']),
            "weight": f"{random.uniform(0.1, 10.0):.1f}kg"
        }
        
        product = {
            "_id": product_id,
            "name": name,
            "description": fake.text(max_nb_chars=200),
            "category": category,
            "brand": brand,
            "sku": f"SKU-{i+1:06d}",
            "base_price": base_price,
            "current_price": round(base_price * random.uniform(0.8, 1.2), 2),
            "stock": {
                "quantity": stock_quantity,
                "is_available": is_available,
                "last_restocked": fake.date_time_between(start_date='-30d', end_date='now')
            },
            "rating": {
                "average": rating,
                "count": review_count
            },
            "tags": tags,
            "features": features,
            "created_at": fake.date_time_between(start_date='-1y', end_date='-1d'),
            "updated_at": datetime.now()
        }
        
        products.append(product)
    
    # Inserir produtos em lotes
    db.products.insert_many(products)
    print(f"✅ {len(products)} produtos criados")

def create_user_interactions(db, num_interactions=5000):
    """Criar interações de usuários com produtos"""
    print(f"\n🔄 Criando {num_interactions} interações...")
    
    interactions = []
    interaction_types = ['view', 'add_to_cart', 'remove_from_cart', 'wishlist', 'review']
    
    # Obter IDs de usuários e produtos
    user_ids = [user['_id'] for user in db.users.find({}, {'_id': 1})]
    product_ids = [product['_id'] for product in db.products.find({}, {'_id': 1})]
    
    for i in range(num_interactions):
        user_id = random.choice(user_ids)
        product_id = random.choice(product_ids)
        interaction_type = random.choices(interaction_types, weights=[50, 20, 5, 15, 10])[0]
        
        # Dados da interação
        timestamp = fake.date_time_between(start_date='-6m', end_date='now')
        
        # Duração da visualização (apenas para views)
        duration = random.randint(5, 300) if interaction_type == 'view' else None
        
        # Rating (apenas para reviews)
        rating = random.randint(1, 5) if interaction_type == 'review' else None
        
        # Contexto da sessão
        session_id = f"session_{random.randint(1, 1000)}"
        device = random.choice(['mobile', 'desktop', 'tablet'])
        
        interaction = {
            "_id": f"interaction_{i+1:06d}",
            "user_id": user_id,
            "product_id": product_id,
            "interaction_type": interaction_type,
            "timestamp": timestamp,
            "duration": duration,
            "rating": rating,
            "context": {
                "session_id": session_id,
                "device": device,
                "referrer": random.choice(['search', 'recommendation', 'category', 'direct', 'social'])
            },
            "created_at": timestamp
        }
        
        interactions.append(interaction)
    
    # Inserir interações em lotes
    db.user_interactions.insert_many(interactions)
    print(f"✅ {len(interactions)} interações criadas")

def create_orders(db, num_orders=2000):
    """Criar pedidos com dados realistas"""
    print(f"\n📦 Criando {num_orders} pedidos...")
    
    orders = []
    statuses = ['pending', 'confirmed', 'shipped', 'delivered', 'cancelled']
    
    # Obter IDs de usuários e produtos
    user_ids = [user['_id'] for user in db.users.find({}, {'_id': 1})]
    product_ids = [product['_id'] for product in db.products.find({}, {'_id': 1})]
    
    for i in range(num_orders):
        order_id = f"order_{i+1:06d}"
        user_id = random.choice(user_ids)
        
        # Data do pedido
        order_date = fake.date_time_between(start_date='-1y', end_date='now')
        status = random.choices(statuses, weights=[5, 10, 15, 65, 5])[0]
        
        # Itens do pedido (1-5 produtos)
        num_items = random.randint(1, 5)
        items = []
        total_amount = 0
        
        for j in range(num_items):
            product_id = random.choice(product_ids)
            quantity = random.randint(1, 3)
            
            # Obter preço do produto
            product = db.products.find_one({'_id': product_id})
            unit_price = product['current_price'] if product else round(random.uniform(10, 500), 2)
            
            item_total = round(unit_price * quantity, 2)
            total_amount += item_total
            
            items.append({
                "product_id": product_id,
                "quantity": quantity,
                "unit_price": unit_price,
                "total_price": item_total
            })
        
        # Endereço de entrega
        shipping_address = {
            "street": fake.street_address(),
            "city": fake.city(),
            "state": fake.state(),
            "zip_code": fake.postcode(),
            "country": "Brasil"
        }
        
        # Método de pagamento
        payment_method = random.choice(['credit_card', 'pix', 'boleto', 'debit_card'])
        
        # Datas de status
        status_dates = {
            "pending": order_date,
            "confirmed": order_date + timedelta(hours=random.randint(1, 24)),
            "shipped": order_date + timedelta(days=random.randint(1, 3)),
            "delivered": order_date + timedelta(days=random.randint(3, 10)),
            "cancelled": order_date + timedelta(hours=random.randint(1, 48))
        }
        
        order = {
            "_id": order_id,
            "user_id": user_id,
            "items": items,
            "total_amount": round(total_amount, 2),
            "status": status,
            "shipping_address": shipping_address,
            "payment_method": payment_method,
            "status_dates": status_dates,
            "created_at": order_date,
            "updated_at": datetime.now()
        }
        
        orders.append(order)
    
    # Inserir pedidos em lotes
    db.orders.insert_many(orders)
    print(f"✅ {len(orders)} pedidos criados")

def create_recommendations(db, num_recommendations=1000):
    """Criar recomendações para usuários"""
    print(f"\n🎯 Criando {num_recommendations} recomendações...")
    
    recommendations = []
    recommendation_types = ['collaborative', 'content_based', 'hybrid', 'trending']
    
    # Obter IDs de usuários e produtos
    user_ids = [user['_id'] for user in db.users.find({}, {'_id': 1})]
    product_ids = [product['_id'] for product in db.products.find({}, {'_id': 1})]
    
    for i in range(num_recommendations):
        user_id = random.choice(user_ids)
        recommendation_type = random.choice(recommendation_types)
        
        # Produtos recomendados (3-10 produtos)
        num_products = random.randint(3, 10)
        recommended_products = random.sample(product_ids, num_products)
        
        # Scores de recomendação
        scores = [round(random.uniform(0.1, 1.0), 3) for _ in range(num_products)]
        
        # Razões da recomendação
        reasons = []
        for j, product_id in enumerate(recommended_products):
            reason = random.choice([
                "Produtos similares",
                "Comprados juntos",
                "Tendência atual",
                "Baseado em histórico",
                "Categoria preferida"
            ])
            reasons.append({
                "product_id": product_id,
                "score": scores[j],
                "reason": reason
            })
        
        # Data da recomendação
        created_at = fake.date_time_between(start_date='-30d', end_date='now')
        
        recommendation = {
            "_id": f"rec_{i+1:06d}",
            "user_id": user_id,
            "recommendation_type": recommendation_type,
            "recommended_products": recommended_products,
            "scores": scores,
            "reasons": reasons,
            "created_at": created_at,
            "expires_at": created_at + timedelta(days=7)
        }
        
        recommendations.append(recommendation)
    
    # Inserir recomendações em lotes
    db.recommendations.insert_many(recommendations)
    print(f"✅ {len(recommendations)} recomendações criadas")

def create_analytics(db):
    """Criar dados de analytics agregados"""
    print(f"\n📊 Criando dados de analytics...")
    
    analytics = []
    
    # Analytics de produtos
    product_analytics = {
        "_id": "product_analytics",
        "type": "product",
        "metrics": {
            "total_products": db.products.count_documents({}),
            "categories": list(db.products.distinct("category")),
            "average_rating": db.products.aggregate([
                {"$group": {"_id": None, "avg_rating": {"$avg": "$rating.average"}}}
            ]).next()["avg_rating"],
            "total_reviews": db.products.aggregate([
                {"$group": {"_id": None, "total_reviews": {"$sum": "$rating.count"}}}
            ]).next()["total_reviews"]
        },
        "created_at": datetime.now()
    }
    
    # Analytics de usuários
    user_analytics = {
        "_id": "user_analytics",
        "type": "user",
        "metrics": {
            "total_users": db.users.count_documents({}),
            "tiers": dict(db.users.aggregate([
                {"$group": {"_id": "$profile.tier", "count": {"$sum": 1}}}
            ])),
            "average_engagement": db.users.aggregate([
                {"$group": {"_id": None, "avg_engagement": {"$avg": "$behavior.engagement_score"}}}
            ]).next()["avg_engagement"]
        },
        "created_at": datetime.now()
    }
    
    # Analytics de vendas
    sales_analytics = {
        "_id": "sales_analytics",
        "type": "sales",
        "metrics": {
            "total_orders": db.orders.count_documents({}),
            "total_revenue": db.orders.aggregate([
                {"$group": {"_id": None, "total_revenue": {"$sum": "$total_amount"}}}
            ]).next()["total_revenue"],
            "average_order_value": db.orders.aggregate([
                {"$group": {"_id": None, "avg_order_value": {"$avg": "$total_amount"}}}
            ]).next()["avg_order_value"]
        },
        "created_at": datetime.now()
    }
    
    analytics.extend([product_analytics, user_analytics, sales_analytics])
    
    # Inserir analytics
    db.analytics.insert_many(analytics)
    print(f"✅ {len(analytics)} registros de analytics criados")

def create_indexes(db):
    """Criar índices para otimizar consultas"""
    print(f"\n🔍 Criando índices...")
    
    try:
        # Índices para usuários
        db.users.create_index("profile.tier")
        db.users.create_index("profile.preferred_device")
        db.users.create_index("profile.preferred_categories")
        db.users.create_index([("profile.location.coordinates", "2dsphere")])
        
        # Índices para produtos
        db.products.create_index("category")
        db.products.create_index("brand")
        db.products.create_index("stock.is_available")
        db.products.create_index("rating.average")
        
        # Índices para interações
        db.user_interactions.create_index("user_id")
        db.user_interactions.create_index("product_id")
        db.user_interactions.create_index("interaction_type")
        db.user_interactions.create_index("timestamp")
        
        # Índices para pedidos
        db.orders.create_index("user_id")
        db.orders.create_index("status")
        db.orders.create_index("created_at")
        
        # Índices para recomendações
        db.recommendations.create_index("user_id")
        db.recommendations.create_index("recommendation_type")
        db.recommendations.create_index("created_at")
        
        print("✅ Índices criados com sucesso")
        
    except Exception as e:
        print(f"⚠️ Erro ao criar alguns índices: {e}")

def main():
    """Função principal para popular o MongoDB"""
    print("🚀 Iniciando população do MongoDB com dados ricos...")
    
    # Conectar ao banco
    db = get_database()
    
    # Limpar collections existentes
    clear_collections(db)
    
    # Criar dados
    create_users(db, num_users=1000)
    create_products(db, num_products=500)
    create_user_interactions(db, num_interactions=5000)
    create_orders(db, num_orders=2000)
    create_recommendations(db, num_recommendations=1000)
    create_analytics(db)
    
    # Criar índices
    create_indexes(db)
    
    # Estatísticas finais
    print(f"\n📈 ESTATÍSTICAS FINAIS:")
    print(f"   - Usuários: {db.users.count_documents({})}")
    print(f"   - Produtos: {db.products.count_documents({})}")
    print(f"   - Interações: {db.user_interactions.count_documents({})}")
    print(f"   - Pedidos: {db.orders.count_documents({})}")
    print(f"   - Recomendações: {db.recommendations.count_documents({})}")
    print(f"   - Analytics: {db.analytics.count_documents({})}")
    
    print(f"\n✅ População do MongoDB concluída com sucesso!")
    print(f"💡 Agora você pode executar as análises com dados ricos e realistas!")

if __name__ == "__main__":
    main()
