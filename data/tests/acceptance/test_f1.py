"""
Pruebas de aceptación para la fase f1 - Selección de clave de partición.
Valida el comportamiento del PartitionKeySelector con diferentes patrones de acceso.
"""

import pytest
from typing import List, Dict, Any
from src.transform.partition_key_evaluator import PartitionKeySelector
from src.transform.models import PartitionKeyDecision


class MockAccessPattern:
    """Simula un patrón de acceso para pruebas."""
    
    def __init__(self, field_name: str, frequency: int, unique_values: int, query_type: str = "find"):
        self.field_name = field_name
        self.frequency = frequency
        self.unique_values = unique_values
        self.query_type = query_type


class TestPartitionKeySelectorAcceptance:
    """Pruebas de aceptación para PartitionKeySelector."""
    
    def setup_method(self):
        self.selector = PartitionKeySelector()
    
    def test_selecciona_clave_por_acceso_frecuente(self):
        """Caso 1: Selecciona clave por acceso frecuente."""
        access_patterns = [
            MockAccessPattern("user_id", frequency=150, unique_values=5000, query_type="find"),
            MockAccessPattern("category", frequency=80, unique_values=25, query_type="aggregate"),
            MockAccessPattern("name", frequency=30, unique_values=1000, query_type="find"),
        ]
        
        result = self.selector.select_key(access_patterns)
        
        assert isinstance(result, PartitionKeyDecision)
        assert result.partition_key == "user_id"
        assert "distribución" in result.justification.lower() or "uniforme" in result.justification.lower()
    
    def test_descarta_clave_con_riesgo_de_hot_partition(self):
        """Caso 2: Descarta clave con riesgo de hot partition."""
        access_patterns = [
            MockAccessPattern("status", frequency=200, unique_values=3, query_type="find"),
            MockAccessPattern("user_id", frequency=100, unique_values=5000, query_type="find"),
            MockAccessPattern("created_at", frequency=50, unique_values=365, query_type="range"),
        ]
        
        result = self.selector.select_key(access_patterns)
        
        assert result.partition_key != "status"
        assert "status" not in result.partition_key
        assert result.partition_key in ["user_id", "created_at"]
    
    def test_falla_con_patrones_de_acceso_invalidos(self):
        """Caso 3: Falla con patrones de acceso inválidos."""
        with pytest.raises(Exception) as exc_info:
            self.selector.select_key([])
        
        assert "inválidos" in str(exc_info.value).lower() or "vacío" in str(exc_info.value).lower()
    
    def test_falla_con_campos_inexistentes(self):
        """Caso 3b: Falla con campos inexistentes."""
        access_patterns = [
            MockAccessPattern("", frequency=100, unique_values=100, query_type="find"),
        ]
        
        with pytest.raises(Exception):
            self.selector.select_key(access_patterns)
    
    def test_evaluar_alternativas_con_metricas(self):
        """Caso 4: Evalúa alternativas con métricas."""
        access_patterns = [
            MockAccessPattern("user_id", frequency=100, unique_values=5000, query_type="find"),
            MockAccessPattern("product_id", frequency=95, unique_values=2000, query_type="find"),
        ]
        
        metrics = self.selector.evaluate_alternatives(access_patterns)
        
        assert isinstance(metrics, dict)
        assert "user_id" in metrics
        assert "product_id" in metrics
        assert "distribution_score" in metrics["user_id"]
        assert "cardinality" in metrics["user_id"]
    
    def test_selecciona_key_cuando_patrones_son_similares(self):
        """Caso 4b: Cuando patrones son similares, selecciona el de mejor distribución."""
        access_patterns = [
            MockAccessPattern("email", frequency=100, unique_values=8000, query_type="find"),
            MockAccessPattern("phone", frequency=100, unique_values=7500, query_type="find"),
        ]
        
        result = self.selector.select_key(access_patterns)
        
        assert isinstance(result, PartitionKeyDecision)
        assert result.partition_key in ["email", "phone"]
    
    def test_justificacion_contiene_patrones_de_consulta(self):
        """Verifica que la justificación documenta los patrones de consulta."""
        access_patterns = [
            MockAccessPattern("user_id", frequency=150, unique_values=5000, query_type="find"),
            MockAccessPattern("category", frequency=80, unique_values=25, query_type="aggregate"),
        ]
        
        result = self.selector.select_key(access_patterns)
        
        assert len(result.query_patterns) > 0
        assert isinstance(result.query_patterns, list)
    
    def test_cardinalidad_se_calcula_correctamente(self):
        """Verifica el cálculo de cardinalidad."""
        access_patterns_alta = [
            MockAccessPattern("id", frequency=100, unique_values=100000, query_type="find"),
        ]
        
        result_alta = self.selector.select_key(access_patterns_alta)
        assert result_alta.cardinality in ["alta", "high"]
        
        access_patterns_baja = [
            MockAccessPattern("status", frequency=100, unique_values=3, query_type="find"),
        ]
        
        result_baja = self.selector.select_key(access_patterns_baja)
        assert result_baja.cardinality in ["baja", "low"]
    
    def test_manejo_de_patrones_con_frecuencia_cero(self):
        """Caso borde: patrones con frecuencia cero no deben ser seleccionados."""
        access_patterns = [
            MockAccessPattern("unused_field", frequency=0, unique_values=10, query_type="find"),
            MockAccessPattern("user_id", frequency=100, unique_values=5000, query_type="find"),
        ]
        
        result = self.selector.select_key(access_patterns)
        
        assert result.partition_key == "user_id"
    
    def test_evaluar_alternativas_retorna_metrizacion_completa(self):
        """Verifica que evaluate_alternatives retorna todas las métricas necesarias."""
        access_patterns = [
            MockAccessPattern("field_a", frequency=100, unique_values=1000, query_type="find"),
            MockAccessPattern("field_b", frequency=80, unique_values=500, query_type="aggregate"),
        ]
        
        metrics = self.selector.evaluate_alternatives(access_patterns)
        
        for field_name in ["field_a", "field_b"]:
            assert field_name in metrics
            field_metrics = metrics[field_name]
            assert "distribution_score" in field_metrics
            assert "cardinality" in field_metrics
            assert "frequency" in field_metrics
            assert "unique_values" in field_metrics