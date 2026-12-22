# Módulo de Terraform para definir roles de base de datos en MongoDB Atlas.
# Implementa roles de consulta con permisos mínimos y restricción de campos sensibles.

# Rol de consulta para usuarios que solo leen datos
resource "mongodbatlas_custom_db_role" "query_role" {
  # TODO(reto): implementa este bloque
}

# Rol de lectura para colección products
resource "mongodbatlas_custom_db_role" "products_reader" {
  project_id = var.project_id
  role_name  = "products_reader"

  collection_name = "products"

  privileges {
    resource {
      db          = var.database_name
      collection  = "products"
    }
    actions = ["find"]
  }

  # Restringir acceso a campos de costo interno
  field_permissions {
    resource {
      db         = var.database_name
      collection = "products"
    }
    fields = ["cost", "supplier_info"]
    access = "none"
  }
}

# Rol de administrador de datos (solo para personal autorizado)
resource "mongodbatlas_custom_db_role" "data_admin" {
  project_id = var.project_id
  role_name  = "data_admin"

  # Este rol tiene permisos completos pero solo en colecciones específicas
  privileges {
    resource {
      db          = var.database_name
      collection  = "orders"
    }
    actions = ["find", "insert", "update", "remove"]
  }

  privileges {
    resource {
      db          = var.database_name
      collection  = "products"
    }
    actions = ["find", "insert", "update", "remove"]
  }

  # Este rol solo está disponible para usuarios específicos
  # Se valida en el nivel de aplicación
}

# Usuario de consulta que usa el rol de solo lectura
resource "mongodbatlas_database_user" "query_user" {
  project_id  = var.project_id
  username    = "query_user"
  password    = var.query_user_password

  # Asignar rol de solo lectura
  roles {
    name           = "query_role"
    database_name  = var.database_name
  }

  # Scope: solo puede acceder al cluster de producción
  scopes {
    name = var.cluster_name
    type = "CLUSTER"
  }

  lifecycle {
    precondition {
      condition     = length(var.query_user_password) >= 12
      error_message = "La contraseña debe tener al menos 12 caracteres"
    }
  }
}

# Usuario administrador (uso interno)
resource "mongodbatlas_database_user" "admin_user" {
  project_id  = var.project_id
  username    = var.admin_username
  password    = var.admin_password

  roles {
    name           = "data_admin"
    database_name  = var.database_name
  }

  roles {
    name           = "readWriteAnyDatabase"
    database_name  = "admin"
  }

  scopes {
    name = var.cluster_name
    type = "CLUSTER"
  }
}

# Variables requeridas

variable "cluster_name" {
  description = "Nombre del cluster"
  type        = string
}

variable "allow_write" {
  description = "Permitir permisos de escritura en el rol de consulta"
  type        = bool
  default     = false
}

variable "query_user_password" {
  description = "Contraseña para el usuario de consulta"
  type        = string
  sensitive   = true
}

variable "admin_username" {
  description = "Nombre de usuario administrador"
  type        = string
  default     = "data_admin"
}

variable "admin_password" {
  description = "Contraseña del administrador"
  type        = string
  sensitive   = true
}

# Outputs
output "query_role_name" {
  description = "Nombre del rol de consulta"
  value       = mongodbatlas_custom_db_role.query_role.role_name
}

output "query_user_username" {
  description = "Nombre de usuario de consulta"
  value       = mongodbatlas_database_user.query_user.username
  sensitive   = true
}

output "restricted_fields" {
  description = "Campos restringidos en el rol de consulta"
  value       = mongodbatlas_custom_db_role.query_role.field_permissions
}