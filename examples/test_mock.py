#
# def test_sends_receipt(mocker):
#     mock_send = mocker.patch(
#         "checkout.send_email",
#         autospec=True,
#     )
#
#     send_receipt("customer@example.com")
#
#     mock_send.assert_called_once_with(
#         "customer@example.com",
#         "Thanks for your order",
#     )
