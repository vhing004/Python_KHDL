def chatbot():
    cau_hoi = input("Bạn có câu hỏi gì không? ").lower()
    
    if cau_hoi == "bạn tên gì":
        print("Tôi là chatbot.")
    else:
        if cau_hoi == "bạn bao nhiêu tuổi":
            print("Tôi không có tuổi.")
        else:
            if cau_hoi == "bạn làm gì":
                print("Tôi đang trả lời câu hỏi của bạn.")
            else:
                if cau_hoi == "hôm nay là ngày gì":
                    print("Hôm nay là một ngày tuyệt vời!")
                else:
                    if cau_hoi == "trời có mưa không":
                        print("Tôi không thể biết được thời tiết, nhưng bạn có thể kiểm tra dự báo thời tiết.")
                    else:
                        print("Xin lỗi, tôi không biết câu trả lời.")

chatbot()
