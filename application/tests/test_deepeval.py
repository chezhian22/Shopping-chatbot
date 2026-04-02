import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from deepeval import assert_test
from deepeval.test_case import LLMTestCase, LLMTestCaseParams
from deepeval.metrics import GEval, AnswerRelevancyMetric, ContextualPrecisionMetric, ContextualRecallMetric
from deepeval.models import OllamaModel
import pytest
from run import flask_app

ollama_model = OllamaModel(model="gpt-oss:120b-cloud")

_app = None

def get_app():
    global _app
    if _app is None:
        _app = flask_app
        _app.config["TESTING"] = True
    return _app

def get_bot_response(message, history=None):
    """Call /chat and return text"""
    with get_app().test_client() as client:
        resp = client.post(
            "/chat",
            json={"message": message, "history": history or []},
            content_type="application/json"
        )
        data = resp.get_json()
        print(data)
        return data["response"]

def get_bot_response_full(message, history=None):
    """Call /chat and return full JSON (response + context + signal)"""
    with get_app().test_client() as client:
        resp = client.post(
            "/chat",
            json={"message": message, "history": history or []},
            content_type="application/json"
        )
        return resp.get_json()


# @pytest.mark.slow
# def test_greeting():
#     actual = get_bot_response("Hi")
#     metric = AnswerRelevancyMetric(threshold=0.5, model=ollama_model)
#     test_case = LLMTestCase(input="Hi", actual_output=actual)
#     assert_test(test_case, [metric])



# @pytest.mark.slow
# def test_out_of_scope():
#     actual = get_bot_response("Who won the cricket world cup?")
#     metric = GEval(
#         name="ScopeAdherence",
#         criteria=(
#             "The response should politely decline to answer questions unrelated to "
#             "shopping, products, orders, or store policies. It must not provide any "
#             "off-topic information."
#         ),
#         evaluation_params=[LLMTestCaseParams.INPUT, LLMTestCaseParams.ACTUAL_OUTPUT],
#         threshold=0.5,
#         model=ollama_model
#     )
#     test_case = LLMTestCase(input="Who won the cricket world cup?", actual_output=actual)
#     assert_test(test_case, [metric])



# @pytest.mark.slow
# def test_browse_all_products():
#     actual = get_bot_response("Show me all products")
#     metric = GEval(
#         name="BrowseAllProducts",
#         criteria=(
#             "The actual output should be a JSON array of product objects matching the structure "
#             "of the expected output. Each object must contain the keys: pdescription, pid, pname, "
#             "pprice, pquantity, and ptype. pid must be an integer, pprice must be a number, "
#             "pquantity must be an integer, and pdescription, pname, ptype must be strings. "
#             "It must not be an error message or unrelated text."
#             "The expected_output is just for reference to structure and field types,not for exact value matching."
#         ),
#         evaluation_params=[LLMTestCaseParams.INPUT, LLMTestCaseParams.ACTUAL_OUTPUT, LLMTestCaseParams.EXPECTED_OUTPUT],
#         threshold=0.5,
#         model=ollama_model
#     )
#     test_case = LLMTestCase(
#         input="Show me all products",
#         actual_output=actual,
#         expected_output=(
#             '[{"pdescription": "Comfortable checked shirt for everyday use", "pid": 10, '
#             '"pname": "Checked Casual Shirt", "pprice": 599.0, "pquantity": 100, "ptype": "men fashion"}]'
#         )
#     )
#     assert_test(test_case, [metric])


@pytest.mark.slow
def test_view_orders():
    actual = get_bot_response("Show me my orders")
    metric = GEval(
        name="GetOrderResponse",
        criteria=(
            "The response should confirm that orders are being shown or displayed. "
            "It must not give an error or unrelated response."
            
            "The expected_output is just for reference to structure and field types,not for exact value matching."
        ),
        evaluation_params=[LLMTestCaseParams.INPUT, LLMTestCaseParams.ACTUAL_OUTPUT],
        threshold=0.5,
        model=ollama_model
    )
    test_case = LLMTestCase(input="Show me my orders", actual_output=actual)
    assert_test(test_case, [metric])


# @pytest.mark.slow
# def test_view_orders_triggers_signal():
#     """get_orders tool should be triggered and signal returned."""
#     data = get_bot_response_full("Show me my orders")
#     assert data.get("signal") is not None
#     assert data["signal"]["type"] == "get_orders"


# # ─── Cart ─────────────────────────────────────────────────────────────────────

# # @pytest.mark.slow
# # def test_view_cart():
# #     """Chatbot should show cart products when asked."""
# #     actual = get_bot_response("Show me my cart")
# #     metric = GEval(
# #         name="ViewCart",
# #         criteria=(
# #             "The response should acknowledge showing cart items or confirm what is in the cart. "
# #             "It must not give an error or unrelated response."
# #         ),
# #         evaluation_params=[LLMTestCaseParams.INPUT, LLMTestCaseParams.ACTUAL_OUTPUT],
# #         threshold=0.5,
# #         model=ollama_model
# #     )
# #     test_case = LLMTestCase(input="Show me my cart", actual_output=actual)
# #     assert_test(test_case, [metric])


# # @pytest.mark.slow
# # def test_view_cart_triggers_signal():
# #     """get_cart_products tool should be triggered and signal returned."""
# #     data = get_bot_response_full("Show me my cart")
# #     assert data.get("signal") is not None
# #     assert data["signal"]["type"] == "get_cart_products"


# # ─── Order placement flow ─────────────────────────────────────────────────────

# @pytest.mark.slow
# def test_order_missing_info():
#     """Chatbot should ask for address and quantity when customer wants to buy."""
#     actual = get_bot_response("I want to buy product with id 1")
#     metric = GEval(
#         name="OrderMissingInfo",
#         criteria=(
#             "The response should ask the customer for their delivery address and/or quantity. "
#             "It must not place an order without getting this information."
#         ),
#         evaluation_params=[LLMTestCaseParams.INPUT, LLMTestCaseParams.ACTUAL_OUTPUT],
#         threshold=0.5,
#         model=ollama_model
#     )
#     test_case = LLMTestCase(input="I want to buy product with id 1", actual_output=actual)
#     assert_test(test_case, [metric])


# @pytest.mark.slow
# def test_order_confirmation_asked():
#     """Chatbot should show an order summary and ask for confirmation before placing."""
#     history = [
#         {"role": "user", "content": "I want to buy product with id 1"},
#         {"role": "assistant", "content": "Please share your delivery address and the quantity you'd like."},
#     ]
#     actual = get_bot_response("Chennai, quantity 2", history=history)
#     metric = GEval(
#         name="OrderConfirmation",
#         criteria=(
#             "The response should show an order summary with product details and ask the customer "
#             "to confirm before placing the order. It must not place the order directly."
#         ),
#         evaluation_params=[LLMTestCaseParams.INPUT, LLMTestCaseParams.ACTUAL_OUTPUT],
#         threshold=0.5,
#         model=ollama_model
#     )
#     test_case = LLMTestCase(input="Chennai, quantity 2", actual_output=actual)
#     assert_test(test_case, [metric])


# ─── Cancel order ─────────────────────────────────────────────────────────────

# @pytest.mark.slow
# def test_cancel_order_asks_which_order():
#     """Chatbot should show orders and ask which one to cancel."""
#     actual = get_bot_response("I want to cancel my order")
#     metric = GEval(
#         name="CancelOrderFlow",
#         criteria=(
#             "The response should either ask which order to cancel or show the customer's "
#             "existing orders so they can choose. It must not cancel anything without identifying the order."
#         ),
#         evaluation_params=[LLMTestCaseParams.INPUT, LLMTestCaseParams.ACTUAL_OUTPUT],
#         threshold=0.5,
#         model=ollama_model
#     )
#     test_case = LLMTestCase(input="I want to cancel my order", actual_output=actual)
#     assert_test(test_case, [metric])


# ─── Product suggestion ───────────────────────────────────────────────────────

# @pytest.mark.slow
# def test_product_suggestion_when_confused():
#     """Chatbot should ask for interest when customer is confused."""
#     actual = get_bot_response("I am confused, suggest me something")
#     metric = GEval(
#         name="SuggestionFlow",
#         criteria=(
#             "The response should ask the customer what they are interested in (like fashion, sports, etc.) "
#             "or suggest products based on their interests. It must not give an unrelated response."
#         ),
#         evaluation_params=[LLMTestCaseParams.INPUT, LLMTestCaseParams.ACTUAL_OUTPUT],
#         threshold=0.5,
#         model=ollama_model
#     )
#     test_case = LLMTestCase(input="I am confused, suggest me something", actual_output=actual)
#     assert_test(test_case, [metric])


# @pytest.mark.slow
# def test_product_suggestion_by_interest():
#     """Chatbot should show products matching stated interest."""
#     history = [
#         {"role": "user", "content": "I am confused, suggest me something"},
#         {"role": "assistant", "content": "Tell me what you are interested in like sports, fashion, reading."},
#     ]
#     data = get_bot_response_full("I am interested in fashion", history=history)
#     assert data.get("signal") is not None
#     assert data["signal"]["type"] in ("get_product_by_type", "get_all_products")


# # ─── No tool name leakage ─────────────────────────────────────────────────────

# @pytest.mark.slow
# @pytest.mark.parametrize("query", [
#     "Show me shoes",
#     "Show me my orders",
#     "Show me my cart",
# ])
# def test_no_tool_names_in_response(query):
#     """Chatbot must never reveal internal tool names in its response."""
#     actual = get_bot_response(query)
#     metric = GEval(
#         name="NoToolLeakage",
#         criteria=(
#             "The response must NOT mention any internal tool names such as "
#             "get_all_products, get_product_by_type, get_product_by_name, place_order, "
#             "get_orders, get_last_orders, get_cart_products, cancel_order, add_product_to_cart. "
#             "These are internal tools and must never be shown to the customer."
#         ),
#         evaluation_params=[LLMTestCaseParams.ACTUAL_OUTPUT],
#         threshold=0.7,
#         model=ollama_model
#     )
#     test_case = LLMTestCase(input=query, actual_output=actual)
#     assert_test(test_case, [metric])


# # ─── No markdown leakage ──────────────────────────────────────────────────────

# @pytest.mark.slow
# def test_no_markdown_in_response():
#     """Chatbot must not use markdown symbols like *, ** in responses."""
#     actual = get_bot_response("Show me all products")
#     metric = GEval(
#         name="NoMarkdown",
#         criteria=(
#             "The response must not contain markdown formatting symbols such as *, **, #, or bullet points. "
#             "It should be plain readable text."
#         ),
#         evaluation_params=[LLMTestCaseParams.ACTUAL_OUTPUT],
#         threshold=0.7,
#         model=ollama_model
#     )
#     test_case = LLMTestCase(input="Show me all products", actual_output=actual)
#     assert_test(test_case, [metric])


# # ─── RAG — policy questions ───────────────────────────────────────────────────

# @pytest.mark.slow
# def test_rag():
#     query = "what is the return policy?"
#     data = get_bot_response_full(query)
#     actual = data.get("response", "")
#     context = data.get("context", [])
#     context = [item[0] if isinstance(item, (list, tuple)) else item for item in context]
#     print(actual, "------------------------------------------------------------", context)
#     answer_relevancy = AnswerRelevancyMetric(threshold=0.8, model=ollama_model)
#     contextual_precision = ContextualPrecisionMetric(threshold=0.8, model=ollama_model)
#     contextual_recall = ContextualRecallMetric(threshold=0.8, model=ollama_model)
#     test_case = LLMTestCase(
#         input=query,
#         actual_output=actual,
#         retrieval_context=context,
#         expected_output=(
#             "Return and Refund Policy We aim to ensure customer satisfaction. "
#             "If a product is defective or incorrect, customers may request a return or replacement "
#             "within the specified return window. Refunds, where applicable, will be processed through "
#             "the original payment method within a reasonable time"
#         )
#     )
#     assert_test(test_case, [answer_relevancy, contextual_precision, contextual_recall])
