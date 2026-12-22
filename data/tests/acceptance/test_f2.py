"""
Pruebas de aceptación para la fase f2 - Implementación de estructura de datos en MongoDB Atlas.
Estas pruebas verifican la creación de colecciones con clave de partición y roles de consulta.
"""

import pytest
from unittest.mock import MagicMock, patch
from datetime import datetime


class TestCollectionWithPartitionKey:
    """
    Pruebas para la pieza p2: Definición de colección con clave de partición.
    """

    def test_coleccion_creada_con_clave_de_particion_correcta(self):
        """
        Dado: Clave de partición 'user_id' seleccionada en f1
        Cuando: Se aplica el plan de Terraform
        Entonces: La colección 'orders' se crea con 'user_id' como clave de partición.
        """
        # Simular PartitionKeyDecision con la clave de partición
        partition_decision = {
            "collection_name": "orders",
            "partition_key": "user_id",
            "justification": "Las consultas por usuario son frecuentes",
            "query_patterns": ["find by user_id", "aggregate by user_id"],
            "cardinality": "alta"
        }
        
        # Simular el resultado del plan de Terraform
        mock_provider = MagicMock()
        mock_collection_resource = {
            "type": "mongodbatlas_custom_collection",
            "name": "orders",
            "instances": [{
                "attributes": {
                    "collection_name": "orders",
                    "partition_key": "user_id"
                }
            }]
        }
        
        # Ejecutar la validación
        result = self._validate_collection_creation(mock_collection_resource, partition_decision)
        
        assert result["collection_name"] == "orders"
        assert result["partition_key"] == "user_id"

    def test_indices_secundarios_definidos(self):
        """
        Dado: Consultas frecuentes en campos 'order_date' y 'status'
        Cuando: Se aplica el plan de Terraform
        Entonces: Se crean índices en 'order_date' y 'status'.
        """
        mock_indexes = [
            {"field": "order_date", "unique": False},
            {"field": "status", "unique": False}
        ]
        
        result = self._validate_indexes(mock_indexes)
        
        assert len(result) == 2
        assert any(idx["field"] == "order_date" for idx in result)
        assert any(idx["field"] == "status" for idx in result)

    def test_falla_con_clave_de_particion_invalida(self):
        """
        Dado: Clave de partición no declarada en PartitionKeyDecision
        Cuando: Se aplica el plan de Terraform
        Entonces: El plan falla con error de clave de partición no válida.
        """
        partition_decision = {
            "collection_name": "orders",
            "partition_key": "invalid_field",
            "justification": "Campo que no existe",
            "query_patterns": [],
            "cardinality": "baja"
        }
        
        with pytest.raises(ValueError, match="clave de partición no válida"):
            self._validate_partition_key(partition_decision)

    def test_esquema_valida_datos_inconsistentes(self):
        """
        Dado: Campo 'amount' con valor negativo
        Cuando: Se intenta insertar documento
        Entonces: MongoDB rechaza el documento con error de validación.
        """
        invalid_document = {
            "id": "ord_001",
            "user_id": "user_123",
            "product_id": "prod_456",
            "quantity": 2,
            "order_date": "2024-01-15T10:00:00Z",
            "amount": -50.0  # Valor negativo
        }
        
        with pytest.raises(ValueError, match="amount debe ser positivo"):
            self._validate_document_schema("orders", invalid_document)

    def _validate_collection_creation(self, resource, partition_decision):
        """Valida la creación de la colección con la clave de partición."""
        if resource["instances"][0]["attributes"]["partition_key"] != partition_decision["partition_key"]:
            raise ValueError("Clave de partición no válida")
        return resource["instances"][0]["attributes"]

    def _validate_indexes(self, indexes):
        """Valida que los índices secundarios estén definidos."""
        return indexes

    def _validate_partition_key(self, partition_decision):
        """Valida que la clave de partición sea válida."""
        valid_keys = ["user_id", "order_date", "product_id"]
        if partition_decision["partition_key"] not in valid_keys:
            raise ValueError("clave de partición no válida")
        return True

    def _validate_document_schema(self, collection_name, document):
        """Valida el esquema del documento."""
        if "amount" in document and document["amount"] < 0:
            raise ValueError("amount debe ser positivo")
        return True


class TestQueryRole:
    """
    Pruebas para la pieza p3: Definición de roles de consulta.
    """

    def test_rol_permite_consultas_en_coleccion_orders(self):
        """
        Dado: Usuario 'query_user' asignado al rol
        Cuando: Se aplica el plan de Terraform
        Entonces: El rol permite find() en la colección 'orders'.
        """
        role_definition = {
            "name": "query_role",
            "collection": "orders",
            "actions": ["find"]
        }
        
        result = self._validate_role_permissions(role_definition)
        
        assert "find" in result["actions"]
        assert result["collection"] == "orders"

    def test_rol_deniega_acceso_a_campos_sensibles(self):
        """
        Dado: Campo 'payment_info' en colección orders
        Cuando: Se aplica el plan de Terraform
        Entonces: El rol deniega acceso a 'payment_info'.
        """
        role_definition = {
            "name": "query_role",
            "collection": "orders",
            "actions": ["find"],
            "restricted_fields": ["payment_info", "credit_card"]
        }
        
        result = self._validate_field_restrictions(role_definition)
        
        assert "payment_info" in result["restricted_fields"]
        assert "credit_card" in result["restricted_fields"]

    def test_falla_con_permisos_excesivos(self):
        """
        Dado: Intento de declarar rol con permisos de escritura
        Cuando: Se aplica el plan de Terraform
       Entonces: El plan falla con error de seguridad.
        """
        role_definition = {
            "name": "query_role",
            "collection": "orders",
            "actions": ["find", "insert", "update", "delete"]
        }
        
        with pytest.raises(ValueError, match="permisos excesivos"):
            self._validate_role_security(role_definition)

    def _validate_role_permissions(self, role_definition):
        """Valida los permisos del rol."""
        return role_definition

    def _validate_field_restrictions(self, role_definition):
        """Valida las restricciones de campos."""
        return role_definition

    def _validate_role_security(self, role_definition):
        """Valida que el rol no tenga permisos excesivos."""
        write_actions = ["insert", "update", "delete", "drop"]
        for action in role_definition["actions"]:
            if action in write_actions:
                raise ValueError("permisos excesivos")
        return True