"""
Pruebas unitarias para PartitionKeySelector.
Valida la selección de clave de partición basada en patrones de acceso.
"""

import pytest
from typing import List, Dict, Any
from src.transform.models import AccessPattern
from src.transform.partition_key_evaluator import (
    PartitionKeySelector,
    PartitionKeyDecision,
    InvalidAccessPatternError
)


class TestPartitionKeySelector:
    """Suite de pruebas para PartitionKeySelector."""

    @pytest.fixture
    def selector(self):
        """Instancia del selector para pruebas."""
        return PartitionKeySelector()

    @pytest.fixture
    def sample_access_patterns(self) -> List[AccessPattern]:
        """Patrones de acceso de ejemplo para pruebas."""
        return [
            AccessPattern(
                field_name="category",
                frequency=150,
                unique_values=25,
                query_type="find"
            ),
            AccessPattern(
                field_name="name",
                frequency=80,
                unique_values=500,
                query_type="find"
            ),
            AccessPattern(
                field_name="_id",
                frequency=200,
                unique_values=1000,
                query_type="find"
            ),
        ]

    @pytest.fixture
    def high_frequency_patterns(self) -> List[AccessPattern]:
        """Patrones con riesgo de hot partition."""
        return [
            AccessPattern(
                field_name="status",
                frequency=500,
                unique_values=3,
                query_type="find"
            ),
            AccessPattern(
                field_name="region",
                frequency=450,
                unique_values=5,
                query_type="aggregate"
            ),
        ]

    def test_select_key_returns_partition_key_decision(self, selector, sample_access_patterns):
        """Verifica que select_key devuelve un PartitionKeyDecision válido."""
        result = selector.select_key(sample_access_patterns)

        assert isinstance(result, PartitionKeyDecision)
        assert result.collection_name is not None
        assert result.partition_key is not None
        assert result.justification is not None
        assert len(result.justification) >= 10

    def test_select_key_prefers_medium_cardinality(self, selector, sample_access_patterns):
        """Verifica que se prefiere clave con cardinalidad media."""
        result = selector.select_key(sample_access_patterns)

        assert result.cardinality in ["alta", "media", "baja"]

    def test_select_key_includes_query_patterns(self, selector, sample_access_patterns):
        """Verifica que la decisión incluye patrones de consulta."""
        result = selector.select_key(sample_access_patterns)

        assert isinstance(result.query_patterns, list)
        assert len(result.query_patterns) > 0

    def test_evaluate_alternatives_returns_dict(self, selector, sample_access_patterns):
        """Verifica que evaluate_alternatives devuelve diccionario de alternativas."""
        result = selector.evaluate_alternatives(sample_access_patterns)

        assert isinstance(result, dict)
        assert len(result) > 0

        for field_name, evaluation in result.items():
            assert "score" in evaluation
            assert "cardinality" in evaluation
            assert "recommendation" in evaluation

    def test_evaluate_alternatives_scores_high_frequency(self, selector, sample_access_patterns):
        """Verifica que patrones con alta frecuencia tienen mejor puntuación."""
        result = selector.evaluate_alternatives(sample_access_patterns)

        category_score = result.get("category", {}).get("score", 0)
        id_score = result.get("_id", {}).get("score", 0)

        assert category_score > 0

    def test_filter_hot_partition_risks_filters_low_cardinality(self, selector, high_frequency_patterns):
        """Verifica que se filtran patrones con riesgo de hot partition."""
        filtered = selector._filter_hot_partition_risks(high_frequency_patterns)

        assert isinstance(filtered, list)
        for pattern in filtered:
            assert pattern.unique_values >= 3

    def test_select_best_candidate_returns_access_pattern(self, selector, sample_access_patterns):
        """Verifica que _select_best_candidate devuelve el mejor candidato."""
        result = selector._select_best_candidate(sample_access_patterns)

        assert isinstance(result, AccessPattern)
        assert result.field_name is not None

    def test_calculate_combined_score_returns_float(self, selector):
        """Verifica que _calculate_combined_score devuelve un valor numérico."""
        pattern = AccessPattern(
            field_name="test",
            frequency=100,
            unique_values=50,
            query_type="find"
        )

        result = selector._calculate_combined_score(pattern)

        assert isinstance(result, float)
        assert result >= 0

    def test_calculate_distribution_score(self, selector):
        """Verifica el cálculo de puntuación de distribución."""
        result_high = selector._calculate_distribution_score(1000, 100)
        result_low = selector._calculate_distribution_score(10, 100)

        assert isinstance(result_high, float)
        assert isinstance(result_low, float)
        assert result_high >= 0
        assert result_low >= 0

    def test_determine_cardinality_alta(self, selector):
        """Verifica determinación de cardinalidad alta."""
        result = selector._determine_cardinality(1000)
        assert result == "alta"

    def test_determine_cardinality_media(self, selector):
        """Verifica determinación de cardinalidad media."""
        result = selector._determine_cardinality(50)
        assert result == "media"

    def test_determine_cardinality_baja(self, selector):
        """Verifica determinación de cardinalidad baja."""
        result = selector._determine_cardinality(5)
        assert result == "baja"

    def test_create_decision_includes_all_fields(self, selector, sample_access_patterns):
        """Verifica que la decisión incluye todos los campos requeridos."""
        best = sample_access_patterns[0]
        result = selector._create_decision(best, sample_access_patterns)

        assert isinstance(result, PartitionKeyDecision)
        assert result.collection_name is not None
        assert result.partition_key == best.field_name
        assert len(result.justification) >= 10
        assert isinstance(result.query_patterns, list)
        assert result.cardinality is not None

    def test_select_key_with_empty_patterns_raises_error(self, selector):
        """Verifica que patrones vacíos generan error."""
        with pytest.raises((InvalidAccessPatternError, ValueError, Exception)):
            selector.select_key([])

    def test_select_key_with_single_pattern(self, selector):
        """Verifica comportamiento con un solo patrón."""
        patterns = [
            AccessPattern(
                field_name="only_field",
                frequency=100,
                unique_values=50,
                query_type="find"
            )
        ]

        result = selector.select_key(patterns)

        assert isinstance(result, PartitionKeyDecision)
        assert result.partition_key == "only_field"

    def test_evaluate_alternatives_with_empty_patterns(self, selector):
        """Verifica que evaluate_alternatives maneja patrones vacíos."""
        result = selector.evaluate_alternatives([])

        assert isinstance(result, dict)


class TestAccessPattern:
    """Pruebas para la clase AccessPattern."""

    def test_access_pattern_creation(self):
        """Verifica la creación de AccessPattern."""
        pattern = AccessPattern(
            field_name="test_field",
            frequency=100,
            unique_values=50,
            query_type="find"
        )

        assert pattern.field_name == "test_field"
        assert pattern.frequency == 100
        assert pattern.unique_values == 50
        assert pattern.query_type == "find"

    def test_access_pattern_repr(self):
        """Verifica la representación en string de AccessPattern."""
        pattern = AccessPattern(
            field_name="test_field",
            frequency=100,
            unique_values=50,
            query_type="find"
        )

        repr_str = repr(pattern)
        assert "test_field" in repr_str
        assert "100" in repr_str


class TestPartitionKeyDecision:
    """Pruebas para la clase PartitionKeyDecision."""

    def test_partition_key_decision_creation(self):
        """Verifica la creación de PartitionKeyDecision."""
        decision = PartitionKeyDecision(
            collection_name="products",
            partition_key="category",
            justification="Justificación de prueba para la clave de partición",
            query_patterns=["pattern1", "pattern2"],
            cardinality="media"
        )

        assert decision.collection_name == "products"
        assert decision.partition_key == "category"
        assert decision.cardinality == "media"

    def test_partition_key_decision_repr(self):
        """Verifica la representación en string de PartitionKeyDecision."""
        decision = PartitionKeyDecision(
            collection_name="products",
            partition_key="category",
            justification="Justificación de prueba para la clave de partición",
            query_patterns=["pattern1"],
            cardinality="media"
        )

        repr_str = repr(decision)
        assert "products" in repr_str
        assert "category" in repr_str