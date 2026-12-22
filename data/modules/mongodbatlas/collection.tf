# Módulo de Terraform para definir colecciones en MongoDB Atlas.
# Implementa la colección 'orders' con clave de partición y validación de esquema.

terraform {
  required_providers {
    mongodbatlas = {
      source  = "mongodb/mongodbatlas"
      version = "~> 1.0"
    }
  }
}

# Colección de orders con clave de partición basada en la decisión de f1
resource "mongodbatlas_custom_collection" "orders" {
  # TODO(reto): implementa este bloque
}

# Colección de products con clave de partición por categoría
resource "mongodbatlas_custom_collection" "products" {
  project_id = var.project_id
  database   = var.database_name
  collection = "products"

  partition_key = {
    field = "category"
    order = 1
  }

  schema = jsonencode({
    "$jsonSchema" : {
      "bsonType" : "object",
      "required" : ["id", "name", "price", "stock", "category"],
      "properties" : {
        "id" : {
          "bsonType" : "string",
          "description" : "Identificador único del producto"
        },
        "name" : {
          "bsonType" : "string",
          "minLength" : 1,
          "maxLength" : 100,
          "description" : "Nombre del producto"
        },
        "price" : {
          "bsonType" : "double",
          "minimum" : 0.01,
          "description" : "Precio del producto"
        },
        "stock" : {
          "bsonType" : "int",
          "minimum" : 0,
          "description" : "Cantidad en inventario"
        },
        "category" : {
          "bsonType" : "string",
          "minLength" : 1,
          "maxLength" : 50,
          "description" : "Categoría del producto"
        }
      }
    }
  })

  indexes = [
    {
      name       = "idx_category"
      field      = "category"
      order      = "asc"
      unique     = false
    },
    {
      name       = "idx_price"
      field      = "price"
      order      = "asc"
      unique     = false
    }
  ]
}

# Variables requeridas para las colecciones
variable "project_id" {
  description = "ID del proyecto en MongoDB Atlas"
  type        = string
}

variable "database_name" {
  description = "Nombre de la base de datos"
  type        = string
  default     = "ecommerce"
}

variable "partition_key" {
  description = "Clave de partición para la colección orders (debe ser 'user_id' u 'order_date')"
  type        = string
  default     = "user_id"
}

# Output para verificar la colección creada
output "orders_collection_name" {
  description = "Nombre de la colección de órdenes"
  value       = mongodbatlas_custom_collection.orders.collection
}

output "orders_partition_key" {
  description = "Clave de partición de la colección de órdenes"
  value       = mongodbatlas_custom_collection.orders.partition_key
}