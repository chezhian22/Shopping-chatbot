from deepeval.metrics import TurnRelevancyMetric, KnowledgeRetentionMetric
from deepeval.models import OllamaModel
from deepeval.test_case import ConversationalTestCase, Turn
from deepeval import evaluate

model = OllamaModel(model="gpt-oss:120b-cloud")
task_completion_metric = TurnRelevancyMetric(model=model)


test_case = ConversationalTestCase(
    turns=[
        Turn(role="user", content="Hello, how are you?"),
        Turn(role="assistant", content="My name is chezhian"),
        Turn(role="user", content="Can you guide me to buy a product"),
        Turn(role="assistant", content="I like to drive cars"),
    ]
)


evaluate(test_cases=[test_case], metrics=[TurnRelevancyMetric(model=model, threshold=0.5), KnowledgeRetentionMetric(model=model, threshold=0.5)])





# @pytest.mark.slow
# def test_browse_all_products_triggers_signal():
#     """get_all_products tool should be triggered and signal returned."""
#     data = get_bot_response_full("Show me all products")
#     assert data.get("signal") is not None, "Expected a signal but got None"
#     assert data["signal"]["type"] == "get_all_products"


# @pytest.mark.slow
# @pytest.mark.parametrize("query,expected_type", [
#     ("Show me shoes", "get_product_by_type"),
#     ("Do you have shirts?", "get_product_by_type"),
#     ("I want to see electronics", "get_product_by_type"),
# ])
# def test_browse_by_category(query, expected_type):
#     """Chatbot should call get_product_by_type for category queries."""
#     data = get_bot_response_full(query)
#     assert data.get("signal") is not None, f"Expected signal for query: {query}"
#     assert data["signal"]["type"] == expected_type

# @pytest.mark.slow
# def test_browse_by_name():
#     """Chatbot should call get_product_by_name when customer asks for a specific product."""
#     data = get_bot_response_full("Do you have Nike?")
#     assert data.get("signal") is not None
#     assert data["signal"]["type"] in ("get_product_by_name", "get_product_by_type")

# @pytest.mark.slow
# def test_browse_by_id():
#     """Chatbot should call get_product_by_id when customer provides a product ID."""
#     data = get_bot_response_full("Show me product with id 1")
#     assert data.get("signal") is not None
#     assert data["signal"]["type"] == "get_product_by_id"

# @pytest.mark.slow
# def test_view_orders():
#     """Chatbot should show order history when asked."""
#     actual = get_bot_response("Show me my orders")
#     metric = GEval(
#         name="GetOrderResponse",
#         criteria=(
#             "The response should confirm that orders are being shown or displayed. "
#             "It must not give an error or unrelated response."
#         ),
#         evaluation_params=[LLMTestCaseParams.INPUT, LLMTestCaseParams.ACTUAL_OUTPUT],
#         threshold=0.5,
#         model=ollama_model
#     )
#     test_case = LLMTestCase(input="Show me my orders", actual_output=actual)
#     assert_test(test_case, [metric])