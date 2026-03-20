import disnake
from disnake.ext import commands, tasks
from disnake import SelectOption, ButtonStyle  
from disnake.ui import Select, View, Button    
import json
import time
import random
import string
import os
import shutil
import asyncio
from datetime import datetime, date
from supabase import create_client, Client

TRIVIA_QUESTIONS = {
    "hack_nao": [
        {"q": "Cái gì đen khi sạch, trắng khi bẩn?", "a": "Cái bảng", "ops": ["Cái bảng", "Than đá", "Tờ giấy", "Cái lốp xe"]},
        {"q": "Con gì đập thì sống, không đập thì chết?", "a": "Con tim", "ops": ["Con tim", "Con muỗi", "Con quay", "Con lắc"]},
        {"q": "Cái gì đi nằm, đứng nằm, nhưng nằm lại đứng?", "a": "Bàn chân", "ops": ["Bàn chân", "Cái võng", "Cái thang", "Cánh cửa"]},
        {"q": "Chuột nào đi bằng 2 chân?", "a": "Chuột Mickey", "ops": ["Chuột Mickey", "Chuột túi", "Chuột cống", "Chuột nhắt"]},
        {"q": "Càng kéo càng ngắn là cái gì?", "a": "Điếu thuốc", "ops": ["Điếu thuốc", "Sợi dây", "Cái quần", "Cái kẹo cao su"]},
        {"q": "Lịch nào dài nhất?", "a": "Lịch sử", "ops": ["Lịch sử", "Lịch vạn niên", "Lịch treo tường", "Lịch âm"]},
        {"q": "Con gì không có xương sống mà vẫn đứng được?", "a": "Con dốc", "ops": ["Con dốc", "Con giun", "Con đỉa", "Con sứa"]},
        {"q": "Quần rộng nhất là quần gì?", "a": "Quần đảo", "ops": ["Quần đảo", "Quần đùi", "Quần jean", "Quần ống loe"]},
        {"q": "Cái gì bạn chia sẻ thì bạn sẽ không còn nó?", "a": "Bí mật", "ops": ["Bí mật", "Tiền bạc", "Niềm vui", "Kiến thức"]},
        {"q": "Con gì ăn lửa với nước?", "a": "Con tàu hỏa", "ops": ["Con tàu hỏa", "Con rồng", "Con thiêu thân", "Con lân"]},
        {"q": "Tay trái cầm được còn tay phải cầm không được?", "a": "Khuỷu tay phải", "ops": ["Khuỷu tay phải", "Cái ly", "Bàn tay trái", "Cây bút"]},
        {"q": "Cái gì càng cất đi càng thấy?", "a": "Cái nhà", "ops": ["Cái nhà", "Tiền tiết kiệm", "Kỷ niệm", "Bóng tối"]},
        {"q": "Cái gì luôn đi đến mà không bao giờ đến nơi?", "a": "Ngày mai", "ops": ["Ngày mai", "Cơn gió", "Bánh xe", "Đám mây"]},
        {"q": "Sông nào không có nước?", "a": "Sông trên bản đồ", "ops": ["Sông trên bản đồ", "Sông Ngân Hà", "Sông Đà", "Sông Lam"]},
        {"q": "Cái gì có miệng mà không nói, có giường không ngủ?", "a": "Con sông", "ops": ["Con sông", "Cái hang", "Miệng núi lửa", "Cái túi"]},
        {"q": "Cái gì chứa nhiều chữ nhất?", "a": "Từ điển", "ops": ["Từ điển", "Cuốn sách", "Thư viện", "Bưu điện"]},
        {"q": "Con đường nào dài nhất?", "a": "Đường đời", "ops": ["Đường đời", "Đường cao tốc", "Đường chân trời", "Đường mòn"]},
        {"q": "Cái gì càng vứt đi càng lớn?", "a": "Cái hố", "ops": ["Cái hố", "Rác thải", "Tình cảm", "Cân nặng"]},
        {"q": "Cái gì có răng mà không có miệng?", "a": "Cái lược", "ops": ["Cái lược", "Cái cưa", "Bánh răng", "Cái kéo"]},
        {"q": "Quả gì năm nào cũng có?", "a": "Quả đất", "ops": ["Quả đất", "Quả cam", "Quả dưa hấu", "Quả chuối"]},
        {"q": "Nắng ba năm ta chưa hề bỏ bạn?", "a": "Cái bóng", "ops": ["Cái bóng", "Cái mũ", "Đôi dép", "Áo khoác"]},
        {"q": "Cái gì chặt không đứt, bứt không rời?", "a": "Nước", "ops": ["Nước", "Sợi dây", "Không khí", "Ánh sáng"]},
        {"q": "Cái gì người mua biết, người bán biết, người dùng không biết?", "a": "Quan tài", "ops": ["Quan tài", "Thuốc ngủ", "Món quà", "Thực phẩm"]},
        {"q": "Cái gì có chân mà không biết đi?", "a": "Cái ghế", "ops": ["Cái ghế", "Con cá", "Bàn chân", "Cái áo"]},
        {"q": "Cái gì luôn đứng yên mà lại dẫn ta đi khắp nơi?", "a": "Con đường", "ops": ["Con đường", "Bản đồ", "Bánh xe", "Đôi giày"]},
        {"q": "Cái gì có mặt mà không có mũi, có tai mà không nghe?", "a": "Cái đồng hồ", "ops": ["Cái đồng hồ", "Đồng xu", "Cái chén", "Cây đàn"]},
        {"q": "Sáng đi bốn chân, trưa đi hai chân, chiều đi ba chân?", "a": "Con người", "ops": ["Con người", "Con chó", "Cái bàn", "Con khỉ"]},
        {"q": "Cái gì không có miệng mà vẫn biết trả lời?", "a": "Tiếng vang", "ops": ["Tiếng vang", "Cái loa", "Radio", "Robot"]},
        {"q": "Bỏ ngoài nướng trong, ăn ngoài bỏ trong là gì?", "a": "Bắp ngô", "ops": ["Bắp ngô", "Củ khoai", "Con cá", "Trứng nướng"]},
        {"q": "Hoa gì biết ăn, biết nói, biết hát?", "a": "Hoa hậu", "ops": ["Hoa hậu", "Hoa loa kèn", "Hoa hồng", "Hoa đồng tiền"]},
        {"q": "Con gì không chân mà leo núi rất nhanh?", "a": "Con mắt", "ops": ["Con mắt", "Con rắn", "Con sên", "Con mây"]},
        {"q": "Cái gì càng phơi nắng càng ướt?", "a": "Cục đá lạnh", "ops": ["Cục đá lạnh", "Cái khăn", "Quần áo", "Làn da"]},
        {"q": "Cái gì của mình nhưng toàn người khác dùng?", "a": "Cái tên", "ops": ["Cái tên", "Số điện thoại", "Tiền bạc", "Khuôn mặt"]},
        {"q": "Nơi nào có đường nhưng không có xe, có nhà không có người?", "a": "Bản đồ", "ops": ["Bản đồ", "Sa mạc", "Nghĩa địa", "Thị trấn ma"]},
        {"q": "Con gì mới sinh ra đã có râu?", "a": "Con dê", "ops": ["Con dê", "Con mèo", "Con tôm", "Con hổ"]},
        {"q": "Cái gì không mượn mà trả?", "a": "Lời chào", "ops": ["Lời chào", "Tiền bạc", "Món quà", "Sách"]},
        {"q": "Cái gì chứa tất cả kho báu thế giới?", "a": "Từ điển", "ops": ["Từ điển", "Ngân hàng", "Đại dương", "Hang động"]},
        {"q": "Cái gì có thể đi lên núi và xuống núi mà không chuyển động?", "a": "Con đường", "ops": ["Con đường", "Đám mây", "Sương mù", "Cơn gió"]},
        {"q": "Vịt gì đi bằng hai chân?", "a": "Tất cả các loại vịt", "ops": ["Tất cả các loại vịt", "Vịt Donald", "Vịt bầu", "Vịt quay"]},
        {"q": "Cái gì bạn chỉ có thể giữ sau khi đã cho đi?", "a": "Lời hứa", "ops": ["Lời hứa", "Tiền bạc", "Bí mật", "Nụ cười"]},
        {"q": "Cái gì mà bạn không thể cầm bằng tay trái?", "a": "Khuỷu tay trái", "ops": ["Khuỷu tay trái", "Bàn tay phải", "Cây bút", "Cái cốc"]},
        {"q": "Cái gì có đầu có đuôi mà không có thân?", "a": "Đồng xu", "ops": ["Đồng xu", "Con rắn", "Sợi dây", "Cây gậy"]},
        {"q": "Cái gì có cổ mà không có đầu?", "a": "Cái áo", "ops": ["Cái áo", "Con vịt", "Cây cầu", "Cái chai"]},
        {"q": "Lỗ tai của con lừa giống lỗ tai con gì nhất?", "a": "Con lừa", "ops": ["Con lừa", "Con ngựa", "Con thỏ", "Con voi"]},
        {"q": "Cái gì có nhiều chìa mà không mở được ổ khóa nào?", "a": "Đàn piano", "ops": ["Đàn piano", "Cây sáo", "Chùm chìa khóa", "Bản đồ"]},
        {"q": "Bạn có thể nhảy cao hơn một tòa nhà không?", "a": "Có, tòa nhà không biết nhảy", "ops": ["Có, tòa nhà không biết nhảy", "Không thể", "Tùy tòa nhà", "Chỉ vận động viên"]},
        {"q": "Cái gì có thể lấp đầy căn phòng mà không chiếm chỗ?", "a": "Ánh sáng", "ops": ["Ánh sáng", "Không khí", "Bóng tối", "Mùi hương"]},
        {"q": "Cái gì càng cạo càng dài?", "a": "Râu", "ops": ["Râu", "Móng tay", "Tóc", "Cái lỗ"]},
        {"q": "Cái gì sinh ra đã biết bay?", "a": "Con chữ", "ops": ["Con chữ", "Con chim", "Con bướm", "Khói"]},
        {"q": "Càng đuổi càng chạy là gì?", "a": "Cái bóng", "ops": ["Cái bóng", "Tên trộm", "Thời gian", "Bánh xe"]}
    ],
    "den_toi": [
        {"q": "Càng mút càng cứng là cái gì?", "a": "Viên kẹo", "ops": ["Viên kẹo", "Cây kem", "Thỏi son", "Con Cu"]},
        {"q": "Trên lông dưới lông, phơi lòng ra giữa?", "a": "Con mắt", "ops": ["Con mắt", "Cái miệng", "Tổ chim", "Cái lon"]},
        {"q": "Vật cứng thọc vào lỗ trống lại ra nước?", "a": "Chấm bánh mì", "ops": ["Chấm bánh mì", "Bơm xe", "Mở khóa", "Pha trà"]},
        {"q": "Thọc vào thì sướng, rút ra thì đau, chảy máu?", "a": "Xỏ bông tai", "ops": ["Xỏ bông tai", "Nhổ răng", "Tiêm thuốc", "Cắt tóc"]},
        {"q": "Cái gì của đàn ông thường dài ra vào buổi sáng?", "a": "Râu", "ops": ["Râu", "Tóc", "Móng tay", "Chiều cao"]},
        {"q": "Lúc cương lúc nhu, lúc nằm lúc đứng là gì?", "a": "Lỗ tai", "ops": ["Lỗ tai", "Cánh tay", "Cái chân", "Cái mũi"]},
        {"q": "Dài như cánh tay, con gái thích cầm và phun nước?", "a": "Vòi hoa sen", "ops": ["Vòi hoa sen", "Vòi cứu hỏa", "Súng nước", "Ống nhựa"]},
        {"q": "Cái gì ở giữa hai chân của người đàn ông?", "a": "Đầu gối", "ops": ["Đầu gối", "Cái ví", "Bàn chân", "Cái quần"]},
        {"q": "Đàn ông ra mồ hôi, phụ nữ ra nước là gì?", "a": "Giặt quần áo", "ops": ["Giặt quần áo", "Nấu ăn", "Tập gym", "Đi bơi"]},
        {"q": "Nằm giữa bụng và đùi, nam có nữ không?", "a": "Túi quần", "ops": ["Túi quần", "Thắt lưng", "Cái rốn", "Đầu gối"]},
        {"q": "Mềm thì lắc, cứng thì đút vào lỗ?", "a": "Chìa khóa", "ops": ["Chìa khóa", "Sợi dây", "Cây kim", "Cúc áo"]},
        {"q": "Khi làm phải nằm, khi xong đứng dậy đi về?", "a": "Nhổ răng", "ops": ["Nhổ răng", "Ngủ trưa", "Massage", "Đi phẫu thuật"]},
        {"q": "Kẹp giữa hai đùi, khi dùng thì phải lắc?", "a": "Xe đạp", "ops": ["Xe đạp", "Bập bênh", "Võng", "Ghế xoay"]},
        {"q": "Vật dài tròn, đưa vào thì thích, rút ra đỏ chót?", "a": "Thỏi son", "ops": ["Thỏi son", "Cây kem", "Xúc xích", "Quả ớt"]},
        {"q": "Thọc vào lỗ thì kêu, rút ra thì chảy nước?", "a": "Bơm xe đạp", "ops": ["Bơm xe đạp", "Ống hút", "Chìa khóa", "Vòi nước"]},
        {"q": "Hai quả tròn tròn, nằm dưới thứ dài dài của đàn ông?", "a": "Hai bàn chân", "ops": ["Hai bàn chân", "Hai con mắt", "Hai cái túi", "Hai viên bi"]},
        {"q": "Cái gì đút vào thì cứng, rút ra thì mềm xèo, nhớp nháp?", "a": "Bánh quy nhúng sữa", "ops": ["Bánh quy nhúng sữa", "Kẹo cao su", "Cọng bún", "Sợi dây"]},
        {"q": "Phụ nữ thích cầm cái gì dài, cứng và có gân?", "a": "Đòn gánh", "ops": ["Đòn gánh", "Tiền cuộn", "Cái bánh mì", "Tay vịn"]},
        {"q": "Thứ gì đàn ông có mà phụ nữ không có, nằm ở dưới thắt lưng?", "a": "Túi quần", "ops": ["Túi quần", "Râu", "Cái ví", "Đầu gối"]},
        {"q": "Cái gì của con gái luôn ẩm ướt?", "a": "Cái lưỡi", "ops": ["Cái lưỡi", "Cái áo", "Đôi mắt", "Mái tóc"]},
        {"q": "Cầm đầu cứng, đút vào lỗ, lắc một hồi ra nước?", "a": "Pha trà túi lọc", "ops": ["Pha trà túi lọc", "Mở khóa", "Quấy bột", "Bơm xe"]},
        {"q": "Đưa vào khe, đẩy lên đẩy xuống thì ra bọt?", "a": "Đánh răng", "ops": ["Đánh răng", "Rửa bát", "Giặt đồ", "Cưa gỗ"]},
        {"q": "Cái gì phồng to khi ở giữa hai chân con gái?", "a": "Cái xe đạp", "ops": ["Cái xe đạp", "Váy xòe", "Cái gối", "Quả bóng"]},
        {"q": "Nông dân thích làm chuyện này trong bóng tối?", "a": "Trồng nấm", "ops": ["Trồng nấm", "Ngủ", "Ăn cơm", "Cày ruộng"]},
        {"q": "Cái gì con gái có, con trai không, khi nói phải há miệng?", "a": "Son môi", "ops": ["Son môi", "Túi xách", "Váy", "Khuyên tai"]},
        {"q": "Tay cầm cái dài, đút vào cái lỗ tròn, thụt ra thụt vào?", "a": "Giã giò", "ops": ["Giã giò", "Chèo thuyền", "Bơm kim tiêm", "Xỏ chỉ"]},
        {"q": "Lúc chưa có thì mong, có rồi thì mệt, nằm xuống là làm?", "a": "Ngủ", "ops": ["Ngủ", "Lấy vợ", "Xây nhà", "Học bài"]},
        {"q": "Cái gì mà đàn ông luôn muốn làm với phụ nữ lạ?", "a": "Làm quen", "ops": ["Làm quen", "Ngủ chung", "Cãi nhau", "Mượn tiền"]},
        {"q": "Cái gì nằm dưới váy của cô giáo?", "a": "Đầu gối", "ops": ["Đầu gối", "Cái bàn", "Đôi giày", "Cái ghế"]},
        {"q": "Cái gì con trai thích nhất ở con gái, bắt đầu bằng chữ L?", "a": "Lòng tốt", "ops": ["Lòng tốt", "Lễ phép", "Lúm đồng tiền", "Lả lơi"]},
        {"q": "Của chàng ở dưới của nàng, chàng rung một tí là nàng kêu rên?", "a": "Chèo thuyền", "ops": ["Chèo thuyền", "Đẩy xe", "Xay lúa", "Võng"]},
        {"q": "Cái gì dài 1 gang tay, đút vào miệng là chảy nước?", "a": "Bàn chải đánh răng", "ops": ["Bàn chải đánh răng", "Cây kem", "Mía", "Cây kẹo mút"]},
        {"q": "Con gì nằm giữa hai chân con gái, có lông quanh miệng?", "a": "Con mèo", "ops": ["Con mèo", "Con chó", "Con chim", "Con hổ"]},
        {"q": "Cái gì con trai có mà con gái thích cầm?", "a": "Cái ví", "ops": ["Cái ví", "Cây kem", "Sổ đỏ", "Điện thoại"]},
        {"q": "Lỗ gì nhỏ nhỏ, đút vào thì đỏ, rút ra thì ra nước?", "a": "Lỗ mũi", "ops": ["Lỗ mũi", "Lỗ tai", "Lỗ kim", "Lỗ cống"]},
        {"q": "Lần đầu làm thì đau, lần sau thì sướng là gì?", "a": "Đi giày mới", "ops": ["Đi giày mới", "Tập gym", "Xỏ khuyên", "Học võ"]},
        {"q": "Thứ gì càng làm càng ra nước?", "a": "Vắt cam", "ops": ["Vắt cam", "Rửa xe", "Bơi lội", "Chạy bộ"]},
        {"q": "Cái gì con trai cầm thì được, con gái cầm thì... cũng được?", "a": "Bình sữa", "ops": ["Bình sữa", "Cái tã", "Đồ chơi", "Cái bát"]},
        {"q": "Trên lông dưới lông, đêm nằm chồng lại?", "a": "Đôi mắt", "ops": ["Đôi mắt", "Cái miệng", "Bàn tay", "Đầu gối"]},
        {"q": "Cái gì của đàn ông thò ra thụt vào khi ăn cơm?", "a": "Yết hầu", "ops": ["Yết hầu", "Cái lưỡi", "Đôi đũa", "Cánh tay"]},
        {"q": "Đút vào lỗ rồi cứ thế mà ngoáy?", "a": "Ngoáy tai", "ops": ["Ngoáy tai", "Mở khóa", "Đánh răng", "Khuấy cafe"]},
        {"q": "Dưới lông trên trắng hếu, đâm vào ra nước?", "a": "Bổ dừa", "ops": ["Bổ dừa", "Gọt xoài", "Lột vỏ chuối", "Vắt chanh"]},
        {"q": "Cái gì nằm trong quần đàn ông, bắt đầu bằng chữ 'C'?", "a": "Chìa khóa", "ops": ["Chìa khóa", "Cái ví", "Con chim", "Cà vạt"]},
        {"q": "Con gái thích thứ gì dài và cứng của đàn ông?", "a": "Sổ đỏ", "ops": ["Sổ đỏ", "Cái ghế", "Cây gậy", "Bàn tay"]},
        {"q": "Cái gì cứng đơ, đâm vào khe, ra bọt trắng?", "a": "Bàn chải", "ops": ["Bàn chải", "Cây súng", "Cây gậy", "Bánh xà phòng"]},
        {"q": "Thứ gì rung rung khi đàn ông sướng?", "a": "Điện thoại", "ops": ["Điện thoại", "Cái bụng", "Trái tim", "Cái chân"]},
        {"q": "Cái gì của con gái thường to ra khi lấy chồng?", "a": "Gia đình", "ops": ["Gia đình", "Cái bụng", "Cái ví", "Kinh nghiệm"]},
        {"q": "Cái gì đen thui, lông lá, nằm giữa hai chân?", "a": "Con gấu bông", "ops": ["Con gấu bông", "Con chó", "Cái quần", "Thảm chùi chân"]},
        {"q": "Khi làm thì nhắm mắt, xong thì cười tươi?", "a": "Chụp ảnh", "ops": ["Chụp ảnh", "Ngủ", "Nằm mơ", "Ăn ngon"]},
        {"q": "Cái gì con trai thích cho vào miệng con gái?", "a": "Nụ hôn", "ops": ["Nụ hôn", "Thỏi son", "Cây kem", "Chiếc nhẫn"]}
    ],
    "iq": [
        {"q": "Bố Mary có 5 con: Nana, Nene, Nini, Nono. Người thứ 5 tên gì?", "a": "Mary", "ops": ["Mary", "Nunu", "Nyny", "Nono con"]},
        {"q": "Tháng nào trong năm có 28 ngày?", "a": "Tháng nào cũng có", "ops": ["Tháng nào cũng có", "Tháng 2", "Tháng 1", "Tháng 12"]},
        {"q": "Tàu điện hướng Nam, gió hướng Bắc. Khói bay hướng nào?", "a": "Không khói", "ops": ["Không khói", "Hướng Nam", "Hướng Bắc", "Hướng Đông"]},
        {"q": "Vượt qua người thứ 2 trong cuộc đua, bạn đứng thứ mấy?", "a": "Thứ 2", "ops": ["Thứ 2", "Thứ 1", "Thứ 3", "Thứ 4"]},
        {"q": "Cái gì đi khắp thế giới mà vẫn ở nguyên một góc?", "a": "Con tem", "ops": ["Con tem", "Bản đồ", "Bóng tối", "Cơn gió"]},
        {"q": "Nhà xanh trái, nhà đỏ phải. Vậy nhà trắng ở đâu?", "a": "Ở Mỹ", "ops": ["Ở Mỹ", "Ở giữa", "Đối diện", "Dưới đất"]},
        {"q": "Hổ bị xích 30m, cỏ cách 31m, làm sao hổ ăn?", "a": "Không ăn cỏ", "ops": ["Không ăn cỏ", "Bứt xích", "Rướn người", "Đợi cỏ mọc"]},
        {"q": "Cái gì có 4 chân nhưng không thể đi?", "a": "Cái bàn", "ops": ["Cái bàn", "Con chó", "Cái giường", "Cái ghế"]},
        {"q": "Cho con voi vào tủ lạnh trong 3 bước?", "a": "Mở-Cho-Đóng", "ops": ["Mở-Cho-Đóng", "Cắt nhỏ", "Đổi tủ", "Không thể"]},
        {"q": "Con gì đầu dê mình ốc?", "a": "Con dốc", "ops": ["Con dốc", "Ốc sên", "Dê núi", "Kỳ lân"]},
        {"q": "Cái gì chứa nhiều nước nhất mà không ướt?", "a": "Bản đồ", "ops": ["Bản đồ", "Đại dương", "Sa mạc", "Ly nước"]},
        {"q": "Phòng cháy, phòng sát thủ, phòng sư tử đói 3 năm?", "a": "Phòng sư tử", "ops": ["Phòng sư tử", "Phòng cháy", "Phòng sát thủ", "Phòng trống"]},
        {"q": "Nến, bếp dầu, đèn lồng. Có 1 que diêm, thắp gì trước?", "a": "Que diêm", "ops": ["Que diêm", "Cây nến", "Bếp dầu", "Đèn lồng"]},
        {"q": "Cái gì càng nhiều thì bạn càng ít thấy?", "a": "Bóng tối", "ops": ["Bóng tối", "Ánh sáng", "Sương mù", "Tiền bạc"]},
        {"q": "Có bao nhiêu chữ C trong câu: 'Con cua có tám cẳng'?", "a": "3", "ops": ["3", "1", "2", "4"]},
        {"q": "Nếu bạn có 3 quả táo và lấy đi 2, bạn còn bao nhiêu quả?", "a": "2", "ops": ["2", "1", "3", "5"]},
        {"q": "Số nào chia cho bất kỳ số nào cũng bằng chính nó?", "a": "Số 0", "ops": ["Số 0", "Số 1", "Số 10", "Không có"]},
        {"q": "Quốc gia nào nhỏ nhất thế giới?", "a": "Vatican", "ops": ["Vatican", "Monaco", "Lào", "Việt Nam"]},
        {"q": "Kim tự tháp nằm ở đâu?", "a": "Ai Cập", "ops": ["Ai Cập", "Ấn Độ", "Mexico", "Trung Quốc"]},
        {"q": "Đỉnh núi nào cao nhất thế giới?", "a": "Everest", "ops": ["Everest", "Phan Xi Păng", "K2", "Phú Sĩ"]},
        {"q": "Hành tinh nào gần mặt trời nhất?", "a": "Sao Thủy", "ops": ["Sao Thủy", "Sao Kim", "Sao Hỏa", "Trái Đất"]},
        {"q": "Con gì biết nói tiếng người?", "a": "Con vẹt", "ops": ["Con vẹt", "Con chó", "Con mèo", "Con khỉ"]},
        {"q": "Thủ đô của Việt Nam là gì?", "a": "Hà Nội", "ops": ["Hà Nội", "TP. Hồ Chí Minh", "Đà Nẵng", "Huế"]},
        {"q": "Bảy viên ngọc rồng có mấy viên?", "a": "7", "ops": ["7", "1", "8", "9"]},
        {"q": "Con gì là biểu tượng của hòa bình?", "a": "Chim bồ câu", "ops": ["Chim bồ câu", "Chim ưng", "Chim phượng hoàng", "Chim công"]},
        {"q": "Ai là người phát minh ra bóng đèn?", "a": "Edison", "ops": ["Edison", "Newton", "Tesla", "Einstein"]},
        {"q": "Đại dương nào rộng nhất?", "a": "Thái Bình Dương", "ops": ["Thái Bình Dương", "Đại Tây Dương", "Ấn Độ Dương", "Bắc Băng Dương"]},
        {"q": "Cái gì có răng mà không cắn được?", "a": "Cái lược", "ops": ["Cái lược", "Con chó", "Cái kéo", "Cây cưa"]},
        {"q": "Kim loại nào dẫn điện tốt nhất?", "a": "Bạc", "ops": ["Bạc", "Đồng", "Vàng", "Sắt"]},
        {"q": "Vitamin nào tốt cho mắt?", "a": "Vitamin A", "ops": ["Vitamin A", "Vitamin C", "Vitamin B", "Vitamin D"]},
        {"q": "Loài chim nào không biết bay?", "a": "Đà điểu", "ops": ["Đà điểu", "Chim sẻ", "Chim đại bàng", "Chim bồ câu"]},
        {"q": "Quả gì không có hạt?", "a": "Quả chuối", "ops": ["Quả chuối", "Quả cam", "Quả táo", "Quả dưa hấu"]},
        {"q": "Nước đóng băng ở bao nhiêu độ C?", "a": "0", "ops": ["0", "100", "-10", "10"]},
        {"q": "Cơ quan nào lớn nhất trong cơ thể người?", "a": "Da", "ops": ["Da", "Gan", "Tim", "Phổi"]},
        {"q": "Một năm có bao nhiêu ngày (không nhuận)?", "a": "365", "ops": ["365", "366", "360", "364"]},
        {"q": "Đồng hồ chỉ 3 giờ 15 phút, góc giữa kim giờ và kim phút là?", "a": "7.5 độ", "ops": ["7.5 độ", "0 độ", "90 độ", "15 độ"]},
        {"q": "Nếu có 10 người và mỗi người bắt tay người kia 1 lần, có bao nhiêu cái bắt tay?", "a": "45", "ops": ["45", "90", "100", "50"]},
        {"q": "Cái gì có thể phá vỡ mà không cần chạm vào?", "a": "Lời hứa", "ops": ["Lời hứa", "Cái ly", "Bức tường", "Trái tim"]},
        {"q": "Nếu bạn có 2 mẹ và 2 con gái đi xem phim, tại sao chỉ có 3 vé?", "a": "Bà, mẹ, con", "ops": ["Bà, mẹ, con", "Mua thiếu", "Trẻ em miễn phí", "Vé đôi"]},
        {"q": "Một người đàn ông đi trong mưa mà không bị ướt tóc, tại sao?", "a": "Ông ta bị hói", "ops": ["Ông ta bị hói", "Ông ta che ô", "Ông ta mặc áo mưa", "Mưa nhỏ"]},
        {"q": "Cái gì luôn đứng sau bạn nhưng bạn không thể chạm vào?", "a": "Quá khứ", "ops": ["Quá khứ", "Cái bóng", "Bàn tay", "Tương lai"]},
        {"q": "Bạn có thể dùng gì để viết lên mặt nước?", "a": "Đá lạnh", "ops": ["Đá lạnh", "Cây bút", "Ngón tay", "Không thể"]},
        {"q": "Con gà có trước hay quả trứng có trước?", "a": "Quả trứng", "ops": ["Quả trứng", "Con gà", "Cả hai", "Không biết"]},
        {"q": "Một máy bay rơi ở biên giới Việt-Lào, người sống sót chôn ở đâu?", "a": "Không chôn người sống", "ops": ["Không chôn người sống", "Việt Nam", "Lào", "Biên giới"]},
        {"q": "Cái gì đi lên thì không bao giờ xuống?", "a": "Tuổi tác", "ops": ["Tuổi tác", "Giá cả", "Đám mây", "Khói"]},
        {"q": "Nếu 3 con mèo bắt 3 con chuột trong 3 phút, 100 con mèo bắt 100 chuột mất mấy phút?", "a": "3", "ops": ["3", "100", "1", "33"]},
        {"q": "Số tiếp theo trong dãy: 2, 4, 8, 16... là?", "a": "32", "ops": ["32", "20", "24", "48"]},
        {"q": "Cái gì thuộc về bạn nhưng bạn ít dùng hơn người khác?", "a": "Cái tên", "ops": ["Cái tên", "Tiền", "Điện thoại", "Quần áo"]},
        {"q": "Tại sao sư tử ăn thịt sống?", "a": "Vì không biết nấu", "ops": ["Vì không biết nấu", "Vì nó thích", "Vì nó đói", "Vì nó mạnh"]},
        {"q": "Cái gì có thể giữ nước nhưng đầy lỗ?", "a": "Miếng bọt biển", "ops": ["Miếng bọt biển", "Cái rổ", "Cái lưới", "Cái bát"]}
    ]
}

SUPABASE_URL = "https://uiegnefqiehwaxyqasoc.supabase.co"
SUPABASE_KEY = "sb_publishable_XFpC_FloWqCOxpyq8tElug_vP3AxryG" 
TOKEN = "Token"
YOUR_OWNER_ID = 1161703655066574959 

IMG_PROPOSE = "https://pic.bstarstatic.com/ugc/9b389053d80e08e628d1a010a61fca06.jpg"

IMG_ACCEPTED = "https://images-ext-1.discordapp.net/external/2oi1Cy9Xv5cyZZyAlIsCwZziT4MYp80aoti_NeHgBm4/https/i.pinimg.com/originals/b3/90/14/b39014ead39e633b23bc4b39110accb3.gif"

GIF_ACTIONS = {
    "hug": "https://i.pinimg.com/originals/0b/6b/d7/0b6bd7ba263b15094cae8450a68ff54b.gif",

    "kiss": "https://media.discordapp.net/attachments/1482657826957692969/1482678913980432465/FqBTvSNjNzeZG.gif?ex=69b7d3d7&is=69b68257&hm=642fdd724f1c080ddf972d45df0fca0afb5e34a943f186b04f23383c3dbeedd0&=",

    "boop": "https://i.pinimg.com/originals/80/f6/89/80f689a9a510e872807ad11b0560c736.gif",

    "pat": "https://i.pinimg.com/originals/f4/1b/39/f41b3974036070fd1c498acf17a3a42e.gif",

    "cuddle": "https://i.pinimg.com/originals/29/df/38/29df3814fd7864a700b8eae7c400741e.gif",

    "holdhands": "https://i.pinimg.com/originals/8b/03/f8/8b03f8be2861cbb09a2071d8f5fd2445.gif",

    "snuggle": "https://i.pinimg.com/originals/18/2b/e9/182be900f6392da2381539a38efc76a4.gif",

    "punch": "https://images-ext-1.discordapp.net/external/1lxHpVog-67e_wNBWnCbxu5eHlsLP7M-rKobIQVeYGo/https/i.pinimg.com/originals/8d/50/60/8d50607e59db86b5afcc21304194ba57.gif",

    "slap": "https://images-ext-1.discordapp.net/external/LOgrN0huoGOPESuPcMzT1uX3iTVNClY-wx3C2dj5qT0/https/c.tenor.com/QhsQeRQypMUAAAAC/slap-bear-slap.gif",

    "kick": "https://i.pinimg.com/originals/15/66/a7/1566a7013db309759e00151de733b7da.gif",

    "bite": "https://i.pinimg.com/originals/c9/1f/7e/c91f7e6ca3f5c157c5e6f6e4ea2e364c.gif",

    "stomp": "https://i.pinimg.com/originals/c5/73/43/c5734372946c41277d06cfa9ea48b112.gif",

    "bully": "https://i.pinimg.com/originals/bb/4b/7a/bb4b7a7559c709ffa26c5301150e07e4.gif",

    "bodyslam": "https://i.pinimg.com/originals/dc/1b/53/dc1b53de8f6510b3152910745b44e5e2.gif",


}



supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

async def is_banned(user_id: int):
    uid_str = str(user_id)
    res = supabase.table("banned_users").select("user_id").eq("user_id", uid_str).execute()
    return len(res.data) > 0

async def get_balance(user_id: int):
    uid_str = str(user_id)
    res = supabase.table("kuromii").select("money").eq("user_id", uid_str).execute()
    if res.data:
        return res.data[0]["money"]
    else:
        supabase.table("kuromii").insert({"user_id": uid_str, "money": 0}).execute()
        return 0

async def add_money(user_id: int, amount: int):
    current_money = await get_balance(user_id)
    new_money = current_money + amount
    supabase.table("kuromii").update({"money": new_money}).eq("user_id", str(user_id)).execute()
    return new_money



def parse_duration(duration_str: str):
    duration_str = duration_str.lower()
    time_dict = {"s": 1, "m": 60, "h": 3600, "d": 86400}
    unit = duration_str[-1]
    if unit not in time_dict: return None
    try:
        return int(duration_str[:-1]) * time_dict[unit]
    except: return None

def format_time(seconds):
    if seconds <= 0: return "Đã kết thúc"
    h, m = divmod(seconds, 3600)
    m, s = divmod(m, 60)
    if h > 0: return f"{h} giờ {m} phút"
    if m > 0: return f"{m} phút {s} giây"
    return f"{s} giây"




bot = commands.InteractionBot(intents=disnake.Intents.all())

@bot.slash_command(name="giveaway")
async def giveaway_group(inter):
    pass

@giveaway_group.sub_command(name="create", description="Tạo một giveaway mới")
async def giveaway_create(inter, reward: str, duration: str, winners: int = 1):
    await inter.response.defer()
    seconds = parse_duration(duration)
    if seconds is None:
        return await inter.edit_original_response(content="❌ Định dạng sai! (VD: 10s, 5m, 1h)")

    now = datetime.now()
    end_time_ts = int(now.timestamp() + seconds)
    
    
    embed = disnake.Embed(
        title=f"**{reward}**",
        description=f"Tham gia bằng cách nhấn 🎉!\n• Chủ trì: {inter.author.mention}\n• Người thắng: **{winners}**\n• Kết thúc: <t:{end_time_ts}:R>",
        color=0xd78bf7, 
        timestamp=now
    )
    embed.set_thumbnail(url=bot.user.display_avatar.url)
    embed.set_footer(text=f"Kết thúc • {datetime.fromtimestamp(end_time_ts).strftime('%d/%m/%Y %H:%M')}")

    await inter.edit_original_response(embed=embed)
    msg = await inter.original_message()
    await msg.add_reaction("🎉")

    await asyncio.sleep(seconds)

    try:
        
        msg = await inter.channel.fetch_message(msg.id)
        reaction = disnake.utils.get(msg.reactions, emoji="🎉")
        
        
        users = [u async for u in reaction.users() if not u.bot] if reaction else []

        if users:
            
            winner_list = random.sample(users, min(len(users), winners))
            mentions = ", ".join([w.mention for w in winner_list])
            
            
            end_emb = disnake.Embed(
                title="🎊 Giveaway đã kết thúc 🎊", 
                description=f"🎁 Phần thưởng: **{reward}**\n🏆 Người trúng: {mentions}\n• Tổ chức bởi: {inter.author.mention}", 
                color=0xd78bf7 
            )
            end_emb.set_thumbnail(url=bot.user.display_avatar.url)
            
            
            await msg.edit(content=None, embed=end_emb)
            
            
            await inter.channel.send(f"Chúc mừng {mentions} đã trúng **{reward}** của {inter.author.mention} tổ chức!")
            
        else:
            await msg.edit(content="🎊 **GIVEAWAY KẾT THÚC (Không ai tham gia)** 🎊", embed=None)
    except Exception as e:
        print(f"Lỗi khi kết thúc Giveaway: {e}")



class HelpDropdown(Select):
    def __init__(self, author):
        self.author = author
        options = [
            SelectOption(label="Kinh Tế", value="economy", emoji="💰", description="Hệ thống tiền tệ & cày cuốc"),
            SelectOption(label="Câu Cá", value="fishing", emoji="🐟", description="Hệ thống câu cá "),
            SelectOption(label="Giải Trí", value="fun", emoji="🎮", description="Game, câu cá & đố vui"),
            SelectOption(label="Tình Cảm", value="love", emoji="💞", description="Kết hôn, ly hôn & couple"),
            SelectOption(label="Tương Tác", value="action", emoji="🎭", description="Hành động giữa các thành viên"),
            SelectOption(label="Cộng Đồng", value="system", emoji="⚙️", description="Admin & Give Away"),
        ]
        super().__init__(placeholder="👉 Chọn một danh mục lệnh tại đây...", min_values=1, max_values=1, options=options)

    async def callback(self, inter: disnake.MessageInteraction):
        if inter.author.id != self.author.id:
            return await inter.response.send_message("Menu này không phải của bạn!", ephemeral=True)

        val = self.values[0]
        embed = disnake.Embed(color=0xd78bf7)
        embed.set_thumbnail(url=inter.bot.user.display_avatar.url)

        if val == "economy":
            embed.title = "💰 DANH MỤC: KINH TẾ"
            embed.description = (
                ">>> `/daily` : Nhận lương mỗi ngày\n"
                "`/xemvitien` : Kiểm tra số dư hiện tại\n"
                "`/chuyentien` : Giao dịch tiền tệ"
            )
        elif val == "fishing":
            embed.title = " DANH MỤC: Câu Cá"
            embed.description = (
                ">>> `/fishing` : Thử vận may đi câu cá\n"
                "`/shoprod` : Menu cần câu\n"
                "`/buyrod` :  mua cần\n"
                "`/rod_inv` : Kho đồ câu cá\n"
                "`/userod` : sử dụng cần câu bằng ID\n"
                "`/upgraderod` : Cường hóa cần câu\n"
                "`/topkuromii` : bảng xếp hạng câu cá & coin"
            )
        elif val == "fun":
            embed.title = "🎮 DANH MỤC: GIẢI TRÍ"
            embed.description = (
                ">>> `/dovui` : Trả lời đố vui nhận 25k\n"
                "`/coinflip` : Cá cược tung đồng xu\n"
                "`/topvoice` : BXH treo voice\n"
                "`confess` : Gửi lời thú tội ẩn danh"
            )
        elif val == "love":
            embed.title = "💞 DANH MỤC: TÌNH CẢM"
            embed.description = (
                ">>> `/marry` : Cầu hôn người ấy\n"
                "`/coupleinfo` : Xem thông tin đôi lứa\n"
                "`/divorce` : Kết thúc một cuộc tình\n"
                "`/topcouple` : BXH điểm tình cảm"
            )
        elif val == "action":
            embed.title = "🎭 DANH MỤC: TƯƠNG TÁC"
            embed.description = (
                "# Thân Mật\n"
                ">>> `/hug` : Trao một cái ôm ấm áp\n"
                "`/kiss` : Một nụ hôn nồng cháy\n"
                "`/pat` : Xoa đầu cưng chiều\n"
                "`/cuddle` : Ôm ngủ\n"
                "`/holdhands` : Nắm tay\n"
                "`/snuggle` : Nịnh\n"
                "`/boop` : Chỉ vào mũi\n"
                "# Bạo lực\n"
                "`/slap` : Tát cho tỉnh người\n"
                "`/punch` : Đấm vỡ mồm\n"
                "`/bite` : Cắn\n"
                "`/stomp` : Tức giận\n"
                "`/bully` : Đấm vỡ mồm\n"
                "`/bodyslam` : Vật ngã\n"
                "`/kick` : Đá vỡ alo"
            )
        elif val == "system":
            embed.title = " DANH MỤC: Give Away & Confes"
            embed.description = (
                ">>> `/setup_confess` : Cài đặt kênh (Admin)\n"
                "`/Givegiveaway create` : tạo 1 GiveAway"
            )

        embed.set_footer(text="Sử dụng Menu để chuyển đổi danh mục")
        await inter.response.edit_message(embed=embed, view=self.view)


class HelpView(View):
    def __init__(self, author):
        super().__init__(timeout=120)
        self.author = author
        
        self.add_item(HelpDropdown(author))
       
        self.add_item(Button(label="Trang Chủ (Web)", url="https://bot-kuromi-dics.netlify.app/", emoji="🌐"))
        self.add_item(Button(label="Hỗ Trợ", style=ButtonStyle.link, url="https://discord.gg/NtXkFJQc", emoji="🆘"))

@bot.slash_command(name="hotro", description="Danh sách lệnh của BOT")
async def hotro(inter: disnake.ApplicationCommandInteraction):
    
    await inter.response.defer() 

    embed = disnake.Embed(
        title=" List lệnh của Kuromii Bot <:33467kuromiii:1484135589732417576>",
        description=(
            "Hí Lu **{}**!\n"
            "Hãy chọn danh mục ở bên dưới để bắt đầu khám phá.\n"
            "Lưu ý: hãy dùng lệnh ``/daily`` để khởi tạo dữ liệu người chơi"
        ).format(inter.author.display_name),
        color=0xd78bf7
    )
    embed.set_image(url="https://i.pinimg.com/originals/36/65/34/3665342ee97ae150a4d7ddbffc176ce8.gif") 
    
    view = HelpView(inter.author)
    
    
    await inter.edit_original_message(embed=embed, view=view)




@bot.slash_command(name="dovui", description="Thử thách trí tuệ nhận 25,000đ")
async def dovui(inter: disnake.ApplicationCommandInteraction):
    
    await inter.response.defer()
    
    
    emb = disnake.Embed(
        title="🧠 ĐỐ VUI KUROMII",
        description=(
            "Hãy chọn một thể loại bên dưới để bắt đầu thử thách!\n\n"
            "💰 **Phần thưởng:** `25,000` <:kcoin:1483904043553263717> cho câu trả lời đúng.\n"
            "⚠️ *Lưu ý: Bạn có 60 giây để lựa chọn.*"
        ),
        color=0xd78bf7
    )
    
    emb.set_thumbnail(url=bot.user.display_avatar.url)

    uid = inter.author.id
    view = disnake.ui.View(timeout=60)

    
    view.add_item(disnake.ui.Button(label="🧠 Hack não", style=disnake.ButtonStyle.primary, custom_id=f"triv_hack_nao_{uid}"))
    view.add_item(disnake.ui.Button(label="🌚 Đen tối", style=disnake.ButtonStyle.danger, custom_id=f"triv_den_toi_{uid}"))
    view.add_item(disnake.ui.Button(label="💡 IQ", style=disnake.ButtonStyle.success, custom_id=f"triv_iq_{uid}"))
    
    
    try:
        await inter.edit_original_response(embed=emb, view=view)
    except Exception as e:
        print(f"Lỗi gửi lệnh đố vui: {e}")

@bot.slash_command(name="shop", description="Cửa hàng quà tặng")
async def shop(inter):
    if await is_banned(inter.author.id):
        return await inter.send("🚫 Bạn đã bị cấm sử dụng Bot!", ephemeral=True)
   
    desc = "Chọn món quà bạn muốn mua bên dưới\n\n"
    for item_name, price in SHOP_ITEMS.items():
        point_value = GIFT_POINTS.get(item_name, 0)
        desc += f"**{item_name}**: {price:,}đ (+{point_value} điểm)\n"

    embed = disnake.Embed(
        title="🛒 SHOP QUÀ TẶNG", 
        description=desc, 
        color=0xd78bf7
    )
    embed.set_thumbnail(url=bot.user.display_avatar.url)
    
    
    options = [
        disnake.SelectOption(label=f"{name} ({price:,}đ)", value=name) 
        for name, price in SHOP_ITEMS.items()
    ][:25] 
    
    select = disnake.ui.StringSelect(
        placeholder="Chọn món quà muốn mua...", 
        options=options, 
        custom_id="shop_select"
    )
    
    
    color=0xf1c40f
   
    options = [disnake.SelectOption(label=f"{n} ({p:,}đ)", value=n) for n, p in SHOP_ITEMS.items()][:25]
    select = disnake.ui.StringSelect(placeholder="Chọn quà...", options=options, custom_id="shop_select")
    await inter.send(embed=embed, components=[disnake.ui.ActionRow(select)])

@bot.slash_command(name="inventory", description="Xem túi đồ của bạn")
async def inventory(inter):
    await inter.response.defer()
    uid_str = str(inter.author.id)
    
    
    res = supabase.table("users_data").select("inventory").eq("user_id", uid_str).execute()
    
    if not res.data or not res.data[0].get("inventory"):
        return await inter.edit_original_message(content="🎒 Túi đồ của bạn đang trống rỗng!")

    inventory = res.data[0]["inventory"]
    msg = "\n".join([f"• **{n}**: x{q}" for n, q in inventory.items() if q > 0])
    
    await inter.edit_original_message(embed=disnake.Embed(title="🎒 TÚI ĐỒ", description=msg or "Trống rỗng", color=0x3498db))


@bot.slash_command(name="gift", description="Tặng quà cho người khác")
async def gift(inter, member: disnake.User): 
    
    if member.id == inter.author.id: return await inter.send("❌ Không thể tự tặng quà chính mình!", ephemeral=True)
    
    uid_str = str(inter.author.id)
    res = supabase.table("users_data").select("inventory").eq("user_id", uid_str).execute()
    
    if not res.data or not res.data[0].get("inventory"):
        return await inter.send("🎒 Bạn không có món quà nào!", ephemeral=True)
    
    inv = res.data[0]["inventory"]
   
    available = [n for n, q in inv.items() if int(q) > 0]
    
    if not available: 
        return await inter.send("🎒 Bạn không có món quà nào!", ephemeral=True)
    
    options = [disnake.SelectOption(label=f"{i} (x{inv[i]})", value=i) for i in available[:25]]
    select = disnake.ui.StringSelect(placeholder="Chọn quà muốn tặng...", options=options, custom_id=f"gift_select_{member.id}")
    await inter.send(f"🎁 Tặng quà cho {member.mention}:", components=[disnake.ui.ActionRow(select)], ephemeral=True)


async def send_interaction(inter, member, action_key, action_text, color):
    if member.id == inter.author.id:
        return await inter.send(f"❌ Bạn không thể tự {action_text} chính mình!", ephemeral=True)

    emb = disnake.Embed(
        description=f" **{inter.author.display_name}** đã {action_text} **{member.display_name}**!",
        color=color
    )
    emb.set_image(url=GIF_ACTIONS.get(action_key))
    
    
    await inter.send(content=f"{member.mention}", embed=emb)



@bot.slash_command(name="hug", description="Ôm ai đó")
async def hug(inter, member: disnake.Member):
    await send_interaction(inter, member, "hug", "ôm", 0xffc0cb)

@bot.slash_command(name="kiss", description="Hôn ai đó")
async def kiss(inter, member: disnake.Member):
    await send_interaction(inter, member, "kiss", "hôn", 0xff0000)

@bot.slash_command(name="boop", description="Chạm mũi ai đó")
async def boop(inter, member: disnake.Member):
    await send_interaction(inter, member, "boop", "Chạm mũi", 0x2c3e50)

@bot.slash_command(name="pat", description="Xoa đầu ai đó")
async def pat(inter, member: disnake.Member):
    await send_interaction(inter, member, "pat", "xoa đầu", 0xf1c40f)

@bot.slash_command(name="cuddle", description="Nằm ôm ấp ai đó")
async def cuddle(inter, member: disnake.Member):
    await send_interaction(inter, member, "cuddle", "Ôm ", 0xf1c40f)

@bot.slash_command(name="holdhands", description="Nắm tay ai đó")
async def holdhands(inter, member: disnake.Member):
    await send_interaction(inter, member, "holdhands", "nắm Tay", 0x2c3e50)

@bot.slash_command(name="snuggle", description="Cọ má đó")
async def snuggle(inter, member: disnake.Member):
    await send_interaction(inter, member, "snuggle", "nũng nịu", 0x2c3e50)

@bot.slash_command(name="punch", description="Đấm ai đó")
async def punch(inter, member: disnake.Member):
    await send_interaction(inter, member, "punch", "đấm vỡ mồm", 0x95a5a6)

@bot.slash_command(name="slap", description="Tát ai đó")
async def slap(inter, member: disnake.Member):
    await send_interaction(inter, member, "slap", "tát vỡ mồm", 0x95a5a6)

@bot.slash_command(name="kick", description="Đá ai đó")
async def kick(inter, member: disnake.Member):
    await send_interaction(inter, member, "kick", "đá rớt răng", 0x95a5a6)

@bot.slash_command(name="bite", description="Đấm ai đó")
async def bite(inter, member: disnake.Member):
    await send_interaction(inter, member, "bite", "cắn", 0x95a5a6)

@bot.slash_command(name="stomp", description="dậm chân bực bội")
async def stomp(inter, member: disnake.Member):
    await send_interaction(inter, member, "stomp", "bực bội với", 0x95a5a6)

@bot.slash_command(name="bully", description="ăn hiếp ai đó")
async def bully(inter, member: disnake.Member):
    await send_interaction(inter, member, "bully", "chọi gối vào mặt", 0x95a5a6)

@bot.slash_command(name="bodyslam", description="quăng quật ai đó")
async def bodyslam(inter, member: disnake.Member):
    await send_interaction(inter, member, "bodyslam", "vật", 0x95a5a6)




@bot.slash_command(name="setup_confess", description="Cài đặt kênh Confession cho server")
@commands.has_permissions(administrator=True)
async def setup_confess(inter, channel: disnake.TextChannel):
    await inter.response.defer(ephemeral=True)
    
    gid_str = str(inter.guild.id)
    
    
    supabase.table("guild_settings").upsert({
        "guild_id": str(inter.guild.id), 
        "confess_channel": channel.id,
        "confess_count": 0
    }).execute()
    
    await inter.edit_original_message(content=f"✅ Đã thiết lập kênh Confession tại: {channel.mention}")


@bot.slash_command(name="confess", description="Gửi confession ẩn danh")
async def confess(inter, nội_dung: str):
  
    if await is_banned(inter.author.id):
        return await inter.send("🚫 Bạn đã bị cấm sử dụng Bot!", ephemeral=True)
    
    await inter.response.defer(ephemeral=True) 
    gid_str = str(inter.guild.id)

   
    res = supabase.table("guild_settings").select("*").eq("guild_id", gid_str).execute()
    
    if not res.data or not res.data[0].get("confess_channel"):
        return await inter.edit_original_message(content="❌ Server chưa setup kênh! Hãy dùng `/setup_confess`.")
    
    g_data = res.data[0]
    channel_id = g_data['confess_channel']
    new_count = g_data['confess_count'] + 1

    
    channel = bot.get_channel(channel_id)
    if not channel: 
        return await inter.edit_original_message(content="❌ Không tìm thấy kênh Confess!")

    
    emb = disnake.Embed(
        title=f"💌 Confession <:33467kuromiii:1484135589732417576> #{new_count}", 
        description=nội_dung, 
        color=0xffffff
    )
    
    emb.set_footer(text=f"Gửi ẩn danh từ thành viên server • Hôm nay lúc {datetime.now().strftime('%H:%M')}")
    
    await channel.send(embed=emb)

    
    supabase.table("guild_settings").update({"confess_count": new_count}).eq("guild_id", gid_str).execute()
    await inter.edit_original_message(content="✅ Đã gửi confession thành công!")


@bot.slash_command(name="collection", description="Xem bộ sưu tập quà tặng bạn đã nhận")
async def collection(inter, member: disnake.Member = None):
    await inter.response.defer()
    target_user = member or inter.author
    uid_str = str(target_user.id)

    res = supabase.table("users_data").select("inventory").eq("user_id", uid_str).execute()
    
    if not res.data or not res.data[0].get("inventory"):
        msg = "Chưa có món quà nào trong bộ sưu tập. 🥺"
    else:
        inv = res.data[0]["inventory"]
        msg = "\n".join([f"🎁 **{n}**: x{q}" for n, q in inv.items() if int(q) > 0])
        if not msg:
            msg = "Chưa có món quà nào trong bộ sưu tập. 🥺"
        
    emb = disnake.Embed(
        title=f"💝 BỘ SƯU TẬP CỦA {target_user.display_name}",
        description=msg,
        color=0xff99cc
    )
    emb.set_thumbnail(url=target_user.display_avatar.url)
    await inter.edit_original_message(embed=emb)

@bot.slash_command(name="coinflip", description="Tung đồng xu cược tiền (Mức cược: 1k - 500k)")
async def coinflip(
    inter: disnake.ApplicationCommandInteraction, 
    tiền_cược: int = commands.Param(description="Số tiền muốn cược", min_value=1000, max_value=500000)
):
    
    user_money = await get_balance(inter.author.id)
    
    
    if user_money < tiền_cược: 
        return await inter.send(f"❌ Bạn không đủ tiền! (Ví của bạn đang có: {int(user_money):,}đ)", ephemeral=True)
    
    
    view = disnake.ui.View()
    
    
    tiền_cược = int(tiền_cược)
    
    
    view.add_item(disnake.ui.Button(
        label="Ngửa", 
        custom_id=f"cf_Ngửa_{tiền_cược}_{inter.author.id}", 
        style=disnake.ButtonStyle.primary
    ))
    
    
    view.add_item(disnake.ui.Button(
        label="Úp", 
        custom_id=f"cf_Úp_{tiền_cược}_{inter.author.id}", 
        style=disnake.ButtonStyle.secondary
    ))
    
    
    await inter.send(f"🪙 Bạn đang cược **{tiền_cược:,}đ**. Hãy chọn một mặt để bắt đầu:", view=view)

@bot.slash_command(name="topvoice", description="Bảng xếp hạng treo máy")
async def topvoice(inter):
    await inter.response.defer()
    
    
    res = supabase.table("users_data").select("user_id", "voice_time").order("voice_time", desc=True).limit(10).execute()
    
    if not res.data:
        return await inter.edit_original_message(content="Hiện chưa có dữ liệu treo máy!")

    embed = disnake.Embed(
        title="🎙️ BXH TREO VOICE (PHÚT)", 
        color=0x9b59b6,
        timestamp=datetime.now()
    )
    
    msg = ""
    for i, row in enumerate(res.data):
        v_time = row.get("voice_time", 0)
        if v_time > 0:
            msg += f"**#{i+1}** <@{row['user_id']}>: `{v_time}` phút\n"
            
    embed.description = msg or "Chưa có ai đạt thời gian treo máy."
    embed.set_footer(text=f"Yêu cầu bởi {inter.author.display_name}")
    
    await inter.edit_original_message(embed=embed)




import asyncio 

@bot.slash_command(name="topkuromii", description="Xem bảng xếp hạng người chơi ưu tú")
async def top(inter: disnake.ApplicationCommandInteraction):
    await inter.response.defer()

    try:
        
        res_money = supabase.table("kuromii").select("user_id, money").order("money", desc=True).limit(10).execute()
        res_fish = supabase.table("users_data").select("user_id, fish_count").order("fish_count", desc=True).limit(10).execute()

       
        async def get_username(u_id):
            u_id = int(u_id)
            user = bot.get_user(u_id)
            if not user:
                try:
                    user = await bot.fetch_user(u_id)
                except:
                    return f"user_{str(u_id)[:5]}"
            return user.name 

        
        money_ids = [r['user_id'] for r in res_money.data] if res_money.data else []
        fish_ids = [r['user_id'] for r in res_fish.data] if res_fish.data else []
        
        
        all_ids = money_ids + fish_ids
        all_names = await asyncio.gather(*(get_username(uid) for uid in all_ids))
        
        
        money_names = all_names[:len(money_ids)]
        fish_names = all_names[len(money_ids):]

        embed = disnake.Embed(
            title="<:33467kuromiii:1484135589732417576> Bảng xếp hạng Kuromii",
            description="Vinh danh những cư dân ưu tú nhất! ✨\n──────────────────────────",
            color=0xd78bf7
        )

        
        money_list = ""
        if res_money.data:
            for i, (name, row) in enumerate(zip(money_names, res_money.data), 1):
                medal = "🥇" if i == 1 else "🥈" if i == 2 else "🥉" if i == 3 else f"**{i}.**"
                money_list += f"{medal} **{name}**: `{row['money']:,}` <:kcoin:1483904043553263717>\n"
        else:
            money_list = "*Chưa có dữ liệu.*"

        
        fish_list = ""
        if res_fish.data:
            for i, (name, row) in enumerate(zip(fish_names, res_fish.data), 1):
                medal = "🥇" if i == 1 else "🥈" if i == 2 else "🥉" if i == 3 else f"**{i}.**"
                count = row.get('fish_count') or 0
                fish_list += f"{medal} **{name}**: `{count:,}` <a:fis1hhh:1484132014394314762>\n"
        else:
            fish_list = "*Chưa có dữ liệu.*"

        embed.add_field(name="<:kcoin:1483904043553263717> Kuromii Coin", value=money_list, inline=True)
        embed.add_field(name="<a:rod:1483911241280786604> Fishing", value=fish_list, inline=True)
        embed.set_footer(text=f"Yêu cầu bởi {inter.author.name}")
        embed.set_thumbnail(url=bot.user.display_avatar.url)

        await inter.edit_original_response(embed=embed)

    except Exception as e:
        print(f"Lỗi lệnh top: {e}")
        await inter.edit_original_response(content="❌ Có lỗi xảy ra khi xử lý danh sách!")
    

FISH_DATA = {
    "Common": {
        "price": (1000, 5000), 
        "chance": 55, 
        "list": [
            "🐟 Cá Rô", "🐟 Cá Diếc", "🐟 Cá Chép", "🐟 Cá Trắm", "🐟 Cá Mương", 
            "🐟 Cá Bống", "🐟 Cá Sặc", "🐟 Cá Trôi", "🐟 Cá Lòng Tong", "🐟 Cá Rô Phi",
            "🐟 Cá Mè", "🐟 Cá Linh", "🐟 Cá Chốt", "🐟 Cá Thiều", "🐟 Cá Suối",
            "🐟 Cá Cơm", "🐟 Cá Liệt", "🐟 Cá Trích", "🐟 Cá Mối", "🐟 Cá Nục"
        ] 
    },
    "Uncommon": {
        "price": (5001, 9999), 
        "chance": 28, 
        "list": [
            "<a:fis1hhh:1484132014394314762> Cá Lóc", "<a:fis1hhh:1484132014394314762> Cá Trê", "<a:fis1hhh:1484132014394314762> Cá Điêu Hồng", "<a:fis1hhh:1484132014394314762> Cá Chim", "<a:fis1hhh:1484132014394314762> Cá Ngừ Nhỏ", 
            "<a:fis1hhh:1484132014394314762> Cá Thu Nhỏ", "<a:fis1hhh:1484132014394314762> Cá Hồi", "<a:fis1hhh:1484132014394314762> Cá Tầm", "<a:fis1hhh:1484132014394314762> Cá Chình", "<a:fis1hhh:1484132014394314762> Cá Đối",
            "<a:fis1hhh:1484132014394314762> Cá Chạch", "<a:fis1hhh:1484132014394314762> Cá Cam", "<a:fis1hhh:1484132014394314762> Cá Bớp", "<a:fis1hhh:1484132014394314762> Cá Bò", "<a:fis1hhh:1484132014394314762> Cá Phèn",
            "<a:fis1hhh:1484132014394314762> Cá Căng", "<a:fis1hhh:1484132014394314762> Cá Khoai", "<a:fis1hhh:1484132014394314762> Cá Hố", "<a:fis1hhh:1484132014394314762> Cá Nhái", "<a:fis1hhh:1484132014394314762>  Cá Úc"
        ] 
    },
    "Rare": {
        "price": (10001, 50000), 
        "chance": 12, 
        "list": [
            "<:ca:1484134487372857494> Cá Hú", "<:ca:1484134487372857494> Cá Bớp", "<:ca:1484134487372857494> Cá Mú", "<:ca:1484134487372857494> Cá Chẽm", "⚔️ Cá Kiếm", 
            "<a:fis1hhh:1484132014394314762> Cá Ngừ Đại Dương", "🐬 Cá Heo Đốm", "🛹 Cá Đuối", "🦜 Cá Phượng Hoàng", "🐉 Cá Rồng",
            "🦑 Mực Lá", "🦞 Tôm Hùm", "🦀 Cua biển", "🐡 Cá thu", "🐟 Cá Ngựa",
            "🦐 Tôm Tích", "🐙 Bạch Tuộc", "🐚 Ốc Vòi Voi", "<:canoc:1484134435548037202> Cá Nóc Hổ", "<a:57252jellyfish:1484134930727440525> Sứa"
        ] 
    },
    "Epic": {
        "price": (50001, 1000000), 
        "chance": 4.5, 
        "list": [
            "🐋 Cá Voi Xanh", "🦈 Cá Mập Trắng", "🐳 Cá Nhà Táng", "🌞 Cá Mặt Trăng", "🦄 Cá Narwhal", 
            "🔨 Cá Mập Đầu Búa", "🗿 Cá Tượng", "✨ Cá Kim Long", "🐘 Cá Hải Tượng", "🐯 Cá Hổ",
            "🌑 Cá Chình Điện", "🌋 Cá Rồng Đen", "🧊 Cá Tuyết Trắng", "🌀 Cá Nhám Mèo", "🎋 Cá Tai Tượng",
            "🏹 Cá Cung Thủ", "👹 Cá Mặt Quỷ", "💎 Cá Pha Lê", "🦴 Cá Rồng Xương", "🌠 Cá Sao Băng"
        ] 
    },
    "Legendary": {
        "price": (1000001, 5000000), 
        "chance": 0.5, 
        "list": [
            "💰 Cá Thần Tài", "🔱 Cá Rồng Vàng", "⛈️ Cá Mập Megalodon", "🖤 Cá Voi Sát Thủ", "🧜‍♀️ Nàng Tiên Cá", 
            "🐢 Cá Long Quy", "🔥 Phượng Hoàng Lửa", "🏛️ Cá Bạc Má Cổ Đại", "🐲 Cá Hố Rồng", "🦑 Thủy Quái Kraken",
            "🌌 Cá Ngân Hà", "🕋 Cá Cổ Thạch", "🏮 Cá Lồng Đèn Quỷ", "❄️ Cá Băng Long", "☀️ Cá Mặt Trời Vàng",
            "🎭 Cá Vô Diện", "🔱 Vua Biển Poseidon", "🧿 Cá Mắt Thần", "👑 Cá Hoàng Gia", "🕰️ Cá Thời Gian"
        ] 
    }
}


ROD_TEMPLATES = {
    
    "truc": {"id": "K001", "name": "Cần Trúc", "price": 5000, "bonus": 0, "emoji": "🎋"},
    "go": {"id": "K002", "name": "Cần Gỗ", "price": 15000, "bonus": 5, "emoji": "<:can_go:1483920039307378908>"},
    "tre_gia": {"id": "K003", "name": "Cần Tre", "price": 30000, "bonus": 10, "emoji": "<:can_tre:1483920480195838033>"},
    "sat": {"id": "K004", "name": "Cần Sắt", "price": 45000, "bonus": 15, "emoji": "⛓️"},
    "dong": {"id": "K005", "name": "Cần Đồng", "price": 70000, "bonus": 20, "emoji": "<:can_dong:1483920726950940914>"},
    
    
    "nhom": {"id": "K006", "name": "Cần Nhôm", "price": 100000, "bonus": 25, "emoji": "<:can_nhom:1483920950960590939>"},
    "thep": {"id": "K007", "name": "Cần Thép ", "price": 180000, "bonus": 30, "emoji": "<:can_thep:1483921174147891231> "},
    "carbon": {"id": "K008", "name": "Cần Carbon", "price": 300000, "bonus": 35, "emoji": "<:can_carbon:1483921712386146424>"},
    "soi_thuy_tinh": {"id": "K009", "name": "Cần Thủy Tinh", "price": 500000, "bonus": 40, "emoji": "<:can_thuy_tinh:1483921927612530699> "},
    "titan": {"id": "K010", "name": "Cần Titan", "price": 800000, "bonus": 45, "emoji": "<:can_titan:1483922101189611700>"},

    
    "bac": {"id": "K011", "name": "Cần Bạc", "price": 1200000, "bonus": 52, "emoji": "<:can_bac:1483922262670446622>"},
    "kimcuong": {"id": "K012", "name": "Cần Kim Cương", "price": 2000000, "bonus": 60, "emoji": "<:can_kim_cuong:1483922632653930606>"},
    "bach_kim": {"id": "K013", "name": "Cần Bạch Kim", "price": 3500000, "bonus": 68, "emoji": "<:can_backim:1483922805367247048> "},
    "mathuat": {"id": "K014", "name": "Cần Ma Thuật", "price": 5000000, "bonus": 75, "emoji": "<:can_mathuat:1483923429903040723>"},
    "am_duong": {"id": "K015", "name": "Cần Âm Dương", "price": 8000000, "bonus": 80, "emoji": "<:can_am_duong:1483923587134918728>"},

    
    "thanthanh": {"id": "K016", "name": "Cần Thánh", "price": 12000000, "bonus": 85, "emoji": "🔱"},
    "long_vuong": {"id": "K017", "name": "Cần Long Vương", "price": 18000000, "bonus": 92, "emoji": "<:can_long:1483924050698043424>"},
    "thien_thach": {"id": "K018", "name": "Cần Thiên Thạch", "price": 25000000, "bonus": 100, "emoji": "<:can_thien_thach:1483924299156033656>"},
    "anh_trang": {"id": "K019", "name": "Cần Ánh Trăng", "price": 40000000, "bonus": 110, "emoji": "<:download21:1483924458375741480>"},
    "vocuc": {"id": "K020", "name": "Cần Vô Cực", "price": 60000000, "bonus": 125, "emoji": "<:can_vo_cuc:1483924633148457041>"},
    "poseidon": {"id": "K021", "name": "Đinh Ba Poseidon", "price": 100000000, "bonus": 140, "emoji": "<:download24:1483925571409805352>"}
} 

STONE_TEMPLATES = {
    "stones": {
        "id": "S01", 
        "name": "Đá Thường", 
        "multiplier": 1, 
        "emoji": "<:dacap1:1483908728037310494>",
        "price": 50000
    },
    "stones_1": {
        "id": "S02", 
        "name": "Đá +1", 
        "multiplier": 2, 
        "emoji": "<:dacap2:1483908786002464919>",
        "price": 100000
    },
    "stones_2": {
        "id": "S03", 
        "name": "Đá +2", 
        "multiplier": 3, 
        "emoji": "<:dacap3:1483908853857910945>",
        "price": 150000
    }
}


class BuyStoneModal(disnake.ui.Modal):
    def __init__(self, stone_type):
        self.stone_type = stone_type 
        stone_info = STONE_TEMPLATES[stone_type]
        
        components = [
            disnake.ui.TextInput(
                label=f"Số lượng {stone_info['name']} muốn mua",
                placeholder=f"Giá: {stone_info['price']:,} xu/viên",
                custom_id="stone_qty",
                style=disnake.TextInputStyle.short,
                min_length=1,
                max_length=3
            )
        ]
        super().__init__(title=f"🛒 MUA {stone_info['name'].upper()}", components=components)

    async def callback(self, inter: disnake.ModalInteraction):
        
        await inter.response.defer(ephemeral=True)
        
        qty_str = inter.text_values["stone_qty"]
        if not qty_str.isdigit():
            return await inter.edit_original_response(content="❌ Vui lòng chỉ nhập số!")
            
        quantity = int(qty_str)
        if quantity <= 0:
            return await inter.edit_original_response(content="❌ Số lượng phải lớn hơn 0!")

        stone_info = STONE_TEMPLATES[self.stone_type]
        total_price = quantity * stone_info['price']
        uid = str(inter.author.id)

        
        res_money = supabase.table("kuromii").select("money").eq("user_id", uid).execute()
        current_money = res_money.data[0].get("money", 0) if res_money.data else 0

        if current_money < total_price:
            return await inter.edit_original_response(
                content=f"❌ Bạn không đủ tiền! Cần `{total_price:,}` xu, bạn hiện có `{current_money:,}` xu."
            )


        res_stone = supabase.table("users_data").select(self.stone_type).eq("user_id", uid).execute()
        current_stones = (res_stone.data[0].get(self.stone_type) or 0) if res_stone.data else 0
        
        new_total = current_stones + quantity

        
        try:
            
            supabase.table("kuromii").update({"money": current_money - total_price}).eq("user_id", uid).execute()
           
            supabase.table("users_data").update({self.stone_type: new_total}).eq("user_id", uid).execute()

            await inter.edit_original_response(
                content=f"<a:tick1:1483910795174740203> Đã mua thành công **{quantity}** viên {stone_info['name']}!\n{stone_info['emoji']} Tổng kho: `{new_total}`\n💰 Chi phí: `{total_price:,} xu`"
            )
        except Exception as e:
            print(f"Lỗi Modal: {e}")
            await inter.edit_original_response(content="❌ Có lỗi xảy ra khi cập nhật dữ liệu!")

class UpgradeStoneShop(disnake.ui.View):
    def __init__(self):
        super().__init__(timeout=None)

    @disnake.ui.select(
        placeholder="💎 Chọn loại đá nâng cấp muốn mua...",
        options=[
            disnake.SelectOption(label="Đá Thường", value="stones", description="Giá: 5,000đ", emoji="<:dacap1:1483908728037310494>"),
            disnake.SelectOption(label="Đá Nâng Cấp +1", value="stones_1", description="Giá: 50,000đ", emoji="<:dacap2:1483908786002464919>"),
            disnake.SelectOption(label="Đá Nâng Cấp +2", value="stones_2", description="Giá: 150,000đ", emoji="<:dacap3:1483908853857910945>")
        ]
    )
    async def select_callback(self, select: disnake.ui.Select, inter: disnake.MessageInteraction):
        
        stone_type = select.values[0]

        await inter.response.send_modal(modal=BuyStoneModal(stone_type))
        


@bot.slash_command(name="userod", description="Trang bị cần câu bằng mã ID")
async def userod(inter, rod_id: str):
    uid = str(inter.author.id)
    res = supabase.table("users_data").select("inventory_rods").eq("user_id", uid).execute()
    inv = res.data[0].get("inventory_rods") or {}
    
    if rod_id not in inv: return await inter.send("❌ ID sai hoặc bạn không sở hữu cần này!")
    
    supabase.table("users_data").update({"current_rod": rod_id}).eq("user_id", uid).execute()
    await inter.send(f"<a:tick1:1483910795174740203> Đã trang bị cần câu mã `{rod_id}`!")

@bot.slash_command(name="rod_inv", description="Xem kho cần câu và đá nâng cấp của bạn")
async def rod_inv(inter: disnake.ApplicationCommandInteraction):
    await inter.response.defer()
    uid = str(inter.author.id)
    
    res = supabase.table("users_data").select("inventory_rods, stones, stones_1, stones_2, current_rod").eq("user_id", uid).execute()
    
    if not res.data:
        return await inter.edit_original_message(content="📦 Kho đồ của bạn đang trống!")
    
    data = res.data[0]
    inv = data.get("inventory_rods") or {}
    equipped_id = data.get("current_rod")

    stone_lines = []
    for key, info in STONE_TEMPLATES.items():
        qty = data.get(key, 0)
        if qty > 0:
          
            line = f"{info['emoji']} **{info['name']}** `{info['id']}`: **{qty:,}** viên"
            stone_lines.append(line)
    
    stone_text = "\n".join(stone_lines) if stone_lines else "Chưa có đá nâng cấp nào."

    emb = disnake.Embed(
        title=f"<a:bag:1483910381549125723> KHO ĐỒ CÂU CÁ - {inter.author.display_name}",
        color=0x2ecc71,
        description=f"💠 **Vật tư nâng cấp:**\n{stone_text}\n" + "─" * 20
    )

    if not inv:
        emb.add_field(name="🎣 Cần câu", value="Bạn chưa sở hữu cần câu nào.", inline=False)
    else:
        for rid, info in inv.items():
            template = ROD_TEMPLATES.get(info['type'], ROD_TEMPLATES['truc'])
            status = "<a:tick1:1483910795174740203> *Đang trang bị*" if rid == equipped_id else f"Dùng: `/userod {rid}`"
            
            current_lvl = info.get('lvl', 0)
            total_bonus = template['bonus'] + (current_lvl * 5)
            
            emb.add_field(
                name=f"{template['emoji']} {template['name']} (ID: `{rid}`)",
                value=f"Cấp độ: `+{current_lvl}`\nMay mắn: `+{total_bonus}%`\n{status}",
                inline=True
            )

    emb.set_footer(text="Mẹo: Dùng /upgrade_rod [ID cần] [ID đá] để cường hóa cần câu!")
    await inter.edit_original_message(embed=emb)    

class EnchantAgainView(disnake.ui.View):
    def __init__(self, author, rid, loai, sl):
        super().__init__(timeout=60)
        self.author = author
        self.rid = rid
        self.loai = loai
        self.sl = sl

    @disnake.ui.button(label="Enchant again!", style=disnake.ButtonStyle.success, emoji="🔨")
    async def enchant_again(self, button: disnake.ui.Button, inter: disnake.MessageInteraction):
       
        if inter.author.id != self.author.id:
            return await inter.response.send_message("❌ Không phải cần của bạn!", ephemeral=True)
        
       
        await inter.response.defer() 
        
        
        button.disabled = True
        await inter.edit_original_response(view=self)
        
        
        await upgrade_rod.callback(inter, rod_id=self.rid, loai_da=self.loai, so_luong=self.sl)


@bot.slash_command(name="upgrade_rod", description="Cường hóa cần câu (Tối đa +20)")
@commands.cooldown(1, 10, commands.BucketType.user)
async def upgrade_rod(
    inter: disnake.ApplicationCommandInteraction, 
    rod_id: str = commands.Param(description="Nhập mã ID cần (Ví dụ: K001)"), 
    loai_da: str = commands.Param(
        name="loai_da",
        choices={
            "S01 - Đá Thường (x1 tỉ lệ)": "stones", 
            "S02 - Đá +1 (x2 tỉ lệ)": "stones_1", 
            "S03 - Đá +2 (x3 tỉ lệ)": "stones_2"
        }
    ),
    so_luong: int = commands.Param(name="so_luong", choices=[1, 10, 20, 30], default=1)
):
    
    is_button = isinstance(inter, disnake.MessageInteraction)
    target_msg = None
    ket_qua = "" 
    
    
    total_rate = 0.0
    upd_fields = {}

    if not is_button:
        await inter.response.defer()
    else:
        
        target_msg = await inter.followup.send("<a:dapdo:1483909951549345924> **Đang đặt cần lên đe... Chờ chút...**")
        await asyncio.sleep(2.0)

    
    uid = str(inter.author.id)
    rid = rod_id.upper().strip()

    try:
        res = supabase.table("users_data").select("*").eq("user_id", uid).execute()
        if not res.data:
            ket_qua = "❌ Không tìm thấy dữ liệu người dùng."
        else:
            data = res.data[0]
            inv = data.get("inventory_rods") or {}
            stones = data.get(loai_da, 0)
            stone_info = STONE_TEMPLATES.get(loai_da)
            
            
            s_emoji = stone_info.get('emoji', '💎')
            s_name = stone_info.get('name', 'Đá')

            
            if rid not in inv:
                ket_qua = f"❌ Bạn không sở hữu cần `{rid}`!"
            elif stones < so_luong:
                ket_qua = f"❌ Không đủ **{so_luong}** viên {s_emoji} **{s_name}**! (Còn: {stones})"
            elif inv[rid].get('lvl', 0) >= 20:
                ket_qua = f"✨ Cần `{rid}` đã đạt cấp tối đa (+20)!"

            
            if not ket_qua:
                current_lvl = inv[rid].get('lvl', 0)
                rates = {0: 0.95, 1: 0.90, 2: 0.85, 3: 0.75, 4: 0.60, 5: 0.45, 6: 0.40, 7: 0.30, 8: 0.15, 9: 0.05, 10: 0.04, 11: 0.03, 12: 0.02, 13: 0.01, 14: 0.008, 15: 0.006, 16: 0.004, 17: 0.002, 18: 0.001, 19: 0.0005}
                
                base_rate = rates.get(current_lvl, 0.0005)
                single_rate = min(base_rate * stone_info['multiplier'], 1.0)
                total_rate = 1 - (1 - single_rate)**so_luong
                is_success = random.random() < total_rate
                
                new_stones = stones - so_luong
                upd_fields = {loai_da: new_stones}

                if is_success:
                    inv[rid]['lvl'] = current_lvl + 1
                    upd_fields["inventory_rods"] = inv
                    status = f"<a:tick1:1483910795174740203> **THÀNH CÔNG!** Cần `{rid}` lên **+{inv[rid]['lvl']}**"
                else:
                    status = f"💥 **THẤT BẠI!** Cần `{rid}` vẫn ở mức **+{current_lvl}**"

                
                supabase.table("users_data").update(upd_fields).eq("user_id", uid).execute()

                ket_qua = (
                    f"{status}\n"
                    f"🍀 May mắn: `{total_rate*100:.2f}%` | Dùng `{so_luong}` viên {s_emoji} `{s_name}`\n"
                    f"📦 Còn lại: `{new_stones:,}` {s_emoji}."
                )

    except Exception as e:
        ket_qua = f"❌ Lỗi hệ thống: `{str(e)}`"

    
    if not ket_qua: ket_qua = "❌ Lỗi xử lý dữ liệu."

    view = EnchantAgainView(inter.author, rid, loai_da, so_luong)
    
    if not is_button:
        await inter.edit_original_response(content=ket_qua, view=view)
    else:
        await target_msg.edit(content=ket_qua, view=view)

@upgrade_rod.error
async def upgrade_rod_error(inter, error):
    if isinstance(error, commands.CommandOnCooldown):
        await inter.response.send_message(f"⏳ Bạn đang thao tác quá nhanh! Hãy đợi `{error.retry_after:.1f}s` nữa.", ephemeral=True)


    supabase.table("users_data").update(update_fields).eq("user_id", uid).execute()
    await inter.edit_original_response(content=msg)
        
SHOP_ITEMS = {
    "Hoa hồng": 50000, "Chocolate": 80000, "Gấu bông": 120000, "Bánh kem": 150000,
    "Nhẫn": 300000, "Nước hoa": 250000, "Kim cương": 800000, "Điện thoại": 1200000,
    "PS5": 2000000, "Xe": 5000000, "Hộp hoa": 200000, "Bánh lớn": 300000,
    "Dây chuyền": 400000, "Đồng hồ": 600000, "Túi xách": 700000, "Laptop": 2500000,
    "Du lịch": 3000000, "Villa": 6000000, "Du thuyền": 8000000, "Đảo riêng": 10000000
}


GIFT_POINTS = {
    "Hoa hồng": 10,
    "Chocolate": 20,
    "Gấu bông": 30,
    "Bánh kem": 40,
    "Nhẫn": 100,
    "Nước hoa": 70,
    "Kim cương": 200,
    "Điện thoại": 300,
    "PS5": 500,
    "Xe": 1000,
    "Hộp hoa": 50,
    "Bánh lớn": 80,
    "Dây chuyền": 150,
    "Đồng hồ": 180,
    "Túi xách": 200,
    "Laptop": 600,
    "Du lịch": 800,
    "Villa": 1500,
    "Du thuyền": 2000,
    "Đảo riêng": 5000
}

@bot.slash_command(name="buyrod", description="Mua cần câu bằng mã ID (K001 - K020)")
async def buyrod(inter: disnake.ApplicationCommandInteraction, rod_id: str):
    await inter.response.defer() 
    
    uid = str(inter.author.id)
    rod_id = rod_id.upper().strip()
    
    selected_rod_key = None
    selected_rod_data = None
    for k, v in ROD_TEMPLATES.items():
        if v['id'] == rod_id:
            selected_rod_key = k
            selected_rod_data = v
            break
    
    if not selected_rod_data:
        return await inter.edit_original_response(content=f"❌ Mã ID `{rod_id}` không tồn tại!")

    res_money = supabase.table("kuromii").select("money").eq("user_id", uid).execute()
    current_money = res_money.data[0].get("money", 0) if res_money.data else 0

    if current_money < selected_rod_data['price']:
        return await inter.edit_original_response(content=f"❌ Bạn không đủ tiền! Cần `{selected_rod_data['price']:,}`<:kcoin:1483904043553263717>.")

    res_user = supabase.table("users_data").select("inventory_rods").eq("user_id", uid).execute()
    inv = (res_user.data[0].get("inventory_rods") or {}) if res_user.data else {}

    if rod_id in inv:
        return await inter.edit_original_response(content=f"⚠️ Bạn đã sở hữu **{selected_rod_data['name']}** rồi!")

    try:
        
        supabase.table("kuromii").update({"money": current_money - selected_rod_data['price']}).eq("user_id", uid).execute()
        
        inv[rod_id] = {"type": selected_rod_key, "lvl": 0}
        supabase.table("users_data").update({"inventory_rods": inv}).eq("user_id", uid).execute()

        await inter.edit_original_response(content=f"<a:tick1:1483910795174740203> Bạn đã mua thành công **{selected_rod_data['name']}** {selected_rod_data['emoji']}!")
    except Exception as e:
        print(f"Lỗi: {e}")
        await inter.edit_original_response(content="❌ Có lỗi xảy ra trong quá trình xử lý!")

@bot.slash_command(name="shoprod", description="Cửa hàng vật phẩm và dụng cụ câu cá")
async def shoprod(inter: disnake.ApplicationCommandInteraction):
    await inter.response.defer()

    embed = disnake.Embed(
        title="🛒 KUROMII FISHING SHOP",
        description=(
            "✨ Mua cần: `/buyrod [Mã ID]`\n"
            "✨ Mua đá: Chọn trong Menu bên dưới\n"
            "──────────────────────────"
        ),
        color=0xc084fc
    )

    field_content = ""
    item_count = 0
    field_number = 1

    for key, rod in ROD_TEMPLATES.items():
        item_count += 1
        
        line = f"**{rod['id']}** | {rod['emoji']} {rod['name']} | `{rod['price']:,}`đ | `+{rod['bonus']}%`🍀\n"
        field_content += line

        
        if item_count % 10 == 0 or item_count == len(ROD_TEMPLATES):
            embed.add_field(
                name=f"📦 DANH SÁCH VẬT PHẨM (P{field_number})", 
                value=field_content, 
                inline=False
            )
            field_content = "" 
            field_number += 1

    embed.set_footer(text="Cần cấp càng cao, tỉ lệ trúng cá hiếm càng lớn!")
    embed.set_thumbnail(url=bot.user.display_avatar.url)

    await inter.edit_original_response(embed=embed, view=UpgradeStoneShop())

@bot.slash_command(name="ship", description="Kiểm tra độ tâm đầu ý hợp giữa hai người")
async def ship(inter: disnake.ApplicationCommandInteraction, 
               user1: disnake.Member, 
               user2: disnake.Member = None):

    if user2 is None:
        user2 = user1
        user1 = inter.author

    if user1.id == user2.id:
        return await inter.response.send_message("Bạn không thể tự ship chính mình (hoặc có thể, nhưng hơi cô đơn đấy)! 😅", ephemeral=True)

    await inter.response.defer()

    
    ship_id = user1.id + user2.id
    random.seed(ship_id)
    percent = random.randint(0, 100)
    random.seed() 

    
    filled_blocks = int(percent / 10)
    bar = "▰" * filled_blocks + "▱" * (10 - filled_blocks)

   
    if percent <= 20:
        msg = "💔 Hai bạn sinh ra là để... tránh xa nhau."
    elif percent <= 50:
        msg = "⚖️ Mối quan hệ này cần rất nhiều nỗ lực!"
    elif percent <= 80:
        msg = "💞 Khá là hợp nhau đấy, tới luôn đi!"
    else:
        msg = "💍 Đám cưới thôi! Định mệnh của đời nhau đây rồi!"

    embed = disnake.Embed(
        title="💞 Đo độ hợp nhau",
        description=f"**{user1.mention}** &  **{user2.mention}**",
        color=0xff69b4
    )
    embed.add_field(name=f"Độ hợp nhau: {percent}%", value=f"**{bar}**\n{msg}", inline=False)
    
    
    await inter.edit_original_response(embed=embed)

@bot.slash_command(name="marry", description="Cầu hôn ai đó")
async def marry(inter, member: disnake.Member):

    if await is_banned(inter.author.id):
        return await inter.send("🚫 Bạn đã bị cấm sử dụng Bot!", ephemeral=True)
    
    if member.id == inter.author.id: return await inter.send("❌ Không thể tự cưới chính mình!", ephemeral=True)
    embed = disnake.Embed(title="💍 LỜI CẦU HÔN", description=f"{member.mention}, bạn có đồng ý kết hôn với {inter.author.mention} không?", color=0xff69b4)
    embed.set_image(url=IMG_PROPOSE)
    view = disnake.ui.View()
    view.add_item(disnake.ui.Button(label="Đồng Ý 💖", style=disnake.ButtonStyle.success, custom_id=f"ma_{member.id}_{inter.author.id}"))
    view.add_item(disnake.ui.Button(label="Từ Chối 💔", style=disnake.ButtonStyle.danger, custom_id=f"mr_{member.id}_{inter.author.id}"))
    await inter.send(embed=embed, view=view)

@bot.slash_command(name="coupleinfo", description="Thông tin chi tiết về cặp đôi")
async def coupleinfo(inter):
    uid_str = str(inter.author.id)
    res_u = supabase.table("users_data").select("partner_id, couple_id").eq("user_id", uid_str).execute()
    
    if not res_u.data or not res_u.data[0].get("partner_id"):
        return await inter.send("💔 Bạn vẫn đang độc thân!", ephemeral=True)
    
    p_id = res_u.data[0]["partner_id"]
    cp_id = res_u.data[0]["couple_id"]
    res_cp = supabase.table("couples_data").select("*").eq("couple_id", cp_id).execute()
    
    cp_data = res_cp.data[0] if res_cp.data else {}
    points = cp_data.get("points") or 0
    streak = cp_data.get("streak") or 0

    emb = disnake.Embed(title="💞 THÔNG TIN CẶP ĐÔI 💞", description="Chúc mừng hai bạn đã bên nhau!", color=0xff69b4)
    
    
    emb.add_field(name="Partner", value=f" {inter.author.mention} ❤️ <@{p_id}>", inline=True)
    emb.add_field(name="Chuỗi lửa", value=f"🔥 `{streak}` ngày", inline=True)
    emb.add_field(name="Điểm thân mật", value=f"✨ `{points:,}đ`", inline=False) 
    emb.set_thumbnail(url="https://i.pinimg.com/originals/88/de/a1/88dea1be7fe423cbb7d28aa2669888da.gif")
    
    hearts = min(points // 1000, 10)
    bar = "❤️" * hearts + "🤍" * (10 - hearts)
    emb.add_field(name=f"Cấp độ thân thiết ({hearts*10}%)", value=bar, inline=False)
    
    emb.set_footer(text=f"ID: {cp_id} • Hôm nay lúc {datetime.now().strftime('%H:%M')}")
    await inter.send(embed=emb)
    


@bot.slash_command(name="couplestreak", description="Tăng chuỗi lửa tình yêu")
async def couplestreak(inter):
    uid_str = str(inter.author.id)
    
   
    res_u = supabase.table("users_data").select("partner_id, couple_id").eq("user_id", uid_str).execute()
    if not res_u.data or not res_u.data[0].get("partner_id"):
        return await inter.send("💔 Bạn chưa kết hôn!", ephemeral=True)

    partner_id = res_u.data[0]["partner_id"]
    cp_id = res_u.data[0]["couple_id"]
    today = str(date.today())

    
    res_cp = supabase.table("couples_data").select("last_streak").eq("couple_id", cp_id).execute()
    if res_cp.data and res_cp.data[0].get("last_streak") == today:
        return await inter.send(f"🔥 Hôm nay hai bạn đã giữ lửa rồi! Hãy quay lại sau 12h đêm nhé.", ephemeral=True)

    
    emb = disnake.Embed(
        title="🔥 GIỮ LỬA TÌNH YÊU", 
        description=f"<@{partner_id}> ơi, hãy xác nhận giữ chuỗi lửa cùng {inter.author.mention} nhé!\n*(Chỉ được thực hiện 1 lần mỗi ngày)*", 
        color=0xe67e22
    )
    view = disnake.ui.View(timeout=60)
    view.add_item(disnake.ui.Button(label="Xác nhận 🔥", style=disnake.ButtonStyle.danger, custom_id=f"stk_{partner_id}"))
    await inter.send(embed=emb, view=view)

@bot.slash_command(name="topcouple", description="Bảng xếp hạng cặp đôi hạnh phúc nhất")
async def topcouple(inter):
    await inter.response.defer()
    
    res = supabase.table("couples_data").select("*").order("points", desc=True).limit(10).execute()
    
    if not res.data:
        return await inter.edit_original_message(content="Chưa có cặp đôi nào trên hệ thống!")

    embed = disnake.Embed(title="🏆 BXH CẶP ĐÔI HẠNH PHÚC", color=0xff69b4)
    msg = ""
    for i, row in enumerate(res.data):
        u1, u2 = row["couple_id"].split("_")
        msg += f"#{i+1} <@{u1}> ❤️ <@{u2}>: `{row['points']:,}đ`\n"
    
    embed.description = msg
    await inter.edit_original_message(embed=embed)

@bot.slash_command(name="divorce", description="Ly hôn")
async def divorce(inter):
    uid_str = str(inter.author.id)
    
    res = supabase.table("users_data").select("partner_id", "couple_id").eq("user_id", uid_str).execute()
    
    if not res.data or not res.data[0]["partner_id"]:
        return await inter.send("💔 Bạn đang độc thân mà!")

    p_id = res.data[0]["partner_id"]
    cp_id = res.data[0]["couple_id"]

   
    supabase.table("users_data").update({"partner_id": None, "couple_id": None}).eq("user_id", uid_str).execute()
    supabase.table("users_data").update({"partner_id": None, "couple_id": None}).eq("user_id", p_id).execute()

    
    supabase.table("couples_data").delete().eq("couple_id", cp_id).execute()

    await inter.send("💔 Hai bạn đã chính thức ly hôn.")



@bot.slash_command(name="xemvitien", description="Kiểm tra ví")
async def xemvitien(inter):
    
    if await is_banned(inter.author.id):
        return await inter.send("🚫 Bạn đã bị cấm sử dụng Bot!", ephemeral=True)
    
    money = await get_balance(inter.author.id)
    await inter.send(f"<a:bag:1483910381549125723> Số dư ví hiện tại: **{money:,} <:kcoin:1483904043553263717>**")


@bot.slash_command(name="daily", description="Nhận quà hằng ngày")
async def daily(inter):
    if await is_banned(inter.author.id):
        return await inter.send("🚫 Bạn đã bị cấm sử dụng Bot!", ephemeral=True)
    
    uid_str = str(inter.author.id)
    uname = inter.author.name 

    
    supabase.table("users_data").upsert({
        "user_id": uid_str, 
        "username": uname 
    }).execute()

    
    supabase.table("users_data").update({
        "username": uname
    }).eq("user_id", uid_str).execute()
    
    uid_str = str(inter.author.id)
    
    res = supabase.table("users_data").select("last_daily").eq("user_id", uid_str).execute()
    today = str(date.today())

    if res.data and res.data[0].get("last_daily") == today:
        return await inter.send("❌ Hôm nay bạn đã nhận quà rồi!", ephemeral=True)
    
    amount = random.randint(10000, 100000)
    new_balance = await add_money(inter.author.id, amount)
    
    
    supabase.table("users_data").upsert({"user_id": uid_str, "last_daily": today}).execute()
    await inter.send(f"<a:bag:1483910381549125723> Bạn nhận được **{amount:,} <:kcoin:1483904043553263717>**! Ví hiện tại: **{new_balance:,} <:kcoin:1483904043553263717>**")


@bot.slash_command(name="chuyentien", description="Chuyển tiền cho người dùng khác")
async def chuyentien(inter, member: disnake.Member, số_tiền: int):
    if member.id == inter.author.id:
        return await inter.send("❌ Bạn không thể tự chuyển tiền cho chính mình!", ephemeral=True)
    if số_tiền <= 0:
        return await inter.send("❌ Số tiền chuyển phải lớn hơn 0!", ephemeral=True)

    balance_gui = await get_balance(inter.author.id)
    if balance_gui < số_tiền:
        return await inter.send(f"❌ Bạn không đủ tiền! Số dư: **{balance_gui:,} <:kcoin:1483904043553263717>**", ephemeral=True)

    
    await add_money(inter.author.id, -số_tiền)
    await add_money(member.id, số_tiền)
    
    new_balance = await get_balance(inter.author.id)

    embed = disnake.Embed(
        title="<a:bag:1483910381549125723> GIAO DỊCH THÀNH CÔNG",
        description=f"Bạn đã chuyển thành công **{số_tiền:,} <:kcoin:1483904043553263717>** cho {member.mention}",
        color=0x2ecc71
    )
    embed.add_field(name="Số dư còn lại", value=f"**{new_balance:,} <:kcoin:1483904043553263717>**")
    await inter.send(embed=embed)

 


class FishAgainView(disnake.ui.View):
    def __init__(self, author):
        super().__init__(timeout=60)
        self.author = author

    @disnake.ui.button(label="Fishing again!", style=disnake.ButtonStyle.primary, emoji="🎣")
    async def fish_again(self, button: disnake.ui.Button, inter: disnake.MessageInteraction):
        
        if inter.author.id != self.author.id:
            return await inter.response.send_message("❌ Đây không phải cần câu của bạn!", ephemeral=True)
        
        
        await fishing.callback(inter) 

import time 

class FishAgainView(disnake.ui.View):
    def __init__(self, author):
        super().__init__(timeout=60)
        self.author = author
        self.last_click = 0 

    @disnake.ui.button(label="Fishing again!", style=disnake.ButtonStyle.primary, emoji="🎣")
    async def fish_again(self, button: disnake.ui.Button, inter: disnake.MessageInteraction):
        
        if inter.author.id != self.author.id:
            return await inter.response.send_message("❌ Đây không phải cần câu của bạn!", ephemeral=True)
        
        
        current_time = time.time()
        if current_time - self.last_click < 2:
            remain = 2 - (current_time - self.last_click)
            return await inter.response.send_message(f"⏳ Bình tĩnh nào! Thử lại sau `{remain:.1f}s`.", ephemeral=True)
        
        
        self.last_click = current_time

        
        button.disabled = True
        await inter.response.edit_message(view=self)
        
        
        await fishing.callback(inter)

@bot.slash_command(name="fishing", description="Câu cá kiếm tiền")
@commands.cooldown(1, 3, commands.BucketType.user)
async def fishing(inter: disnake.ApplicationCommandInteraction):
    
    is_button = isinstance(inter, disnake.MessageInteraction)
    
    if is_button:
        await inter.followup.send(content="<a:rod:1483911241280786604> Đang quăng cần...", ephemeral=True) # Tạo cảm giác chờ
        send_method = inter.followup.send
    else:
        await inter.response.defer()
        send_method = inter.edit_original_response

    uid = str(inter.author.id)
   
    supabase.table("kuromii").update({"username": inter.author.display_name}).eq("user_id", uid).execute()
    supabase.table("users_data").update({"username": inter.author.display_name}).eq("user_id", uid).execute()
    
    res = supabase.table("users_data").select("*").eq("user_id", uid).execute()
    if not res.data:
        return await send_method(content="❌ Bạn chưa có dữ liệu! Hãy sử dụng `/daily` trước.")
    
    data = res.data[0]
    inv = data.get("inventory_rods") or {}
    equipped_id = data.get("current_rod")

    if not equipped_id or equipped_id not in inv:
        return await send_method(content="❌ Bạn chưa trang bị cần câu hãy dùng lệnh `/shoprod` để mua cần và `/userod [id]` để trang bị cần!")


    rod_data = inv[equipped_id]
    temp = ROD_TEMPLATES.get(rod_data['type'], {"bonus": 0})
    current_lvl = rod_data['lvl']
    

    ranks = ["Common", "Uncommon", "Rare", "Epic", "Legendary"]
    weights = [55.0, 28.0, 12.0, 4.5, 0.5] 


    tier = random.choices(ranks, weights=weights, k=1)[0]
    fish = random.choice(FISH_DATA[tier]["list"])
    money = random.randint(*FISH_DATA[tier]["price"])
    
    await add_money(uid, money)
    
    
    new_count = (data.get("fish_count") or 0) + 1
    uname = inter.author.display_name 

    try:
        
        supabase.table("users_data").update({
            "fish_count": new_count,
            "username": uname
        }).eq("user_id", uid).execute()
        
        
        supabase.table("kuromii").update({
            "username": uname
        }).eq("user_id", uid).execute()
        
    except Exception as e:
        print(f"⚠️ Lỗi cập nhật tên (Có thể do thiếu cột trên Supabase): {e}")

    msg = (f"<a:rod:1483911241280786604> **{inter.author.display_name}** câu được **[{tier}] {fish}**!\n"
           f"<a:bag:1483910381549125723> Bán được: `{money:,}` <:kcoin:1483904043553263717>. (Tổng: {new_count})")
    
    view = FishAgainView(inter.author)
    

    if is_button:
        await inter.channel.send(content=msg, view=view)
    else:
        await inter.edit_original_response(content=msg, view=view)


@bot.event
async def on_slash_command_error(inter, error):
    if isinstance(error, commands.CommandOnCooldown):
        await inter.response.send_message(
            f"⏳ Chờ chút! Bạn cần nghỉ ngơi `{round(error.retry_after)} giây` nữa mới có thể câu tiếp.", 
            ephemeral=True
        )
    else:
        raise error


@bot.slash_command(name="addmoney", description="Nạp tiền cho mem (Admin)")
async def addmoney(inter, member: disnake.Member, số_tiền: int):
    if inter.author.id != YOUR_OWNER_ID: 
        return await inter.send("❌ Chỉ Chủ Bot mới dùng được!", ephemeral=True)
    
    new_balance = await add_money(member.id, số_tiền)
    await inter.send(f"👑 Đã cấp **{số_tiền:,}đ** cho {member.mention}! Ví mới: **{new_balance:,} <:kcoin:1483904043553263717>**")


@bot.slash_command(name="resetmoney", description="Reset tiền của một người về 0")
async def resetmoney(inter, member: disnake.Member):
    if inter.author.id != YOUR_OWNER_ID: 
        return await inter.send("❌ Chỉ Chủ Bot mới dùng được!", ephemeral=True)
    
    
    supabase.table("kuromii").update({"money": 0}).eq("user_id", str(member.id)).execute()
    await inter.send(f"Sweep! Đã reset ví của {member.mention} về **0 <:kcoin:1483904043553263717>**!")

@bot.slash_command(name="ban_uid", description="Cấm một ID người dùng sử dụng Bot")
async def ban_uid(inter, user_id: str):

    if inter.author.id != YOUR_OWNER_ID: 
        return await inter.send("❌ Chỉ Chủ Bot mới dùng được!", ephemeral=True)
    

    supabase.table("banned_users").upsert({"user_id": str(user_id)}).execute()
    
    await inter.send(f"🚫 Đã chặn ID `{user_id}` khỏi hệ thống Bot thành công.")


@bot.slash_command(name="unban_uid", description="Gỡ cấm cho một ID")
async def unban_uid(inter, user_id: str):

    if inter.author.id != YOUR_OWNER_ID: 
        return await inter.send("❌ Chỉ Chủ Bot mới dùng được!", ephemeral=True)
    
    supabase.table("banned_users").delete().eq("user_id", str(user_id)).execute()
    
    await inter.send(f"✅ Đã gỡ cấm cho ID `{user_id}` thành công.")



@bot.event
async def on_slash_command_error(inter, error):
    if isinstance(error, commands.CommandOnCooldown):

        return await inter.send(
            f"⏳ Bạn đang thao tác quá nhanh! Vui lòng thử lại sau {error.retry_after:.1f} giây.", 
            ephemeral=True 
        )

@bot.event
async def on_interaction(inter: disnake.Interaction):
    if inter.type != disnake.InteractionType.component:
        return

    uid = str(inter.author.id)
    cid = inter.component.custom_id


    if await is_banned(inter.author.id):
        return await inter.response.send_message("🚫 Bạn đã bị cấm sử dụng Bot!", ephemeral=True)


    if cid.startswith("ma_") or cid.startswith("mr_"):
        _, target_id, author_id = cid.split("_")
        
        if uid != target_id:
            return await inter.send("❌ Đây không phải lời cầu hôn dành cho bạn!", ephemeral=True)
            
        await inter.response.defer()
        
        if cid.startswith("mr_"): 
            return await inter.edit_original_response(content=f"💔 <@{author_id}> ơi, {inter.author.mention} đã từ chối lời cầu hôn...", embed=None, view=None)


        cp_id = f"{min(int(author_id), int(target_id))}_{max(int(author_id), int(target_id))}"
        

        supabase.table("users_data").upsert({"user_id": author_id, "partner_id": target_id, "couple_id": cp_id}).execute()
        supabase.table("users_data").upsert({"user_id": target_id, "partner_id": author_id, "couple_id": cp_id}).execute()
        

        supabase.table("couples_data").upsert({"couple_id": cp_id, "points": 0, "streak": 0}).execute()
        
        emb = disnake.Embed(title="💖 ĐÁM CƯỚI THẾ KỶ", description=f"Chúc mừng {inter.author.mention} và <@{author_id}> đã về chung một nhà!", color=0xff69b4)
        emb.set_image(url=IMG_ACCEPTED)
        await inter.edit_original_response(content=None, embed=emb, view=None)

    elif cid.startswith("stk_"):
        partner_id = cid.split("_")[1]
        if uid != partner_id:
            return await inter.send("❌ Chỉ người yêu mới được xác nhận!", ephemeral=True)
        
        res_u = supabase.table("users_data").select("couple_id").eq("user_id", uid).execute()
        cp_id = res_u.data[0].get("couple_id") if res_u.data else None

        if not cp_id:
            return await inter.send("💔 Hai bạn không còn trong mối quan hệ!", ephemeral=True)
            
        res_cp = supabase.table("couples_data").select("streak", "points").eq("couple_id", cp_id).execute()
        if res_cp.data:
            new_streak = (res_cp.data[0].get("streak") or 0) + 1
            new_points = (res_cp.data[0].get("points") or 0) + 10
            
            supabase.table("couples_data").update({"streak": new_streak, "points": new_points}).eq("couple_id", cp_id).execute()
            await inter.response.edit_message(content=f"🔥 Đã tăng chuỗi lửa! Hiện tại: **{new_streak}**", embed=None, view=None)


    if cid.startswith("triv_"):
        parts = cid.split("_")
        category = f"{parts[1]}_{parts[2]}" if len(parts) > 3 else parts[1]
        owner_id = parts[-1] 

        if str(inter.author.id) != str(owner_id):
            return await inter.send("❌ Đây không phải lượt chơi của bạn!", ephemeral=True)

        q_data = random.choice(TRIVIA_QUESTIONS[category])

        ten_tieng_viet = {
            "hack_nao": "🧠 Hack Não",
            "den_toi": "🌑 Đen Tối",
            "iq": "💡 IQ"
        }
        ten_hien_thi = ten_tieng_viet.get(category, category)

        emb = disnake.Embed(
            title=f"Thể Loại: {ten_hien_thi}", 
            description=f"**{q_data['q']}**", 
            color=0x3498db
        )
    
        random_ops = q_data['ops'].copy()
        random.shuffle(random_ops)
    
        view = disnake.ui.View(timeout=30)
        for i, op in enumerate(random_ops):
            is_correct = "t" if op == q_data['a'] else "f"
            view.add_item(disnake.ui.Button(
                label=op,
                style=disnake.ButtonStyle.secondary,
                custom_id=f"quizv_{is_correct}_{q_data['a']}_{owner_id}_{i}"
            ))
        await inter.response.edit_message(embed=emb, view=view)

    elif cid.startswith("quizv_"):
        parts = cid.split("_")
        is_true = parts[1] == "t"
        answer = parts[2]
        owner_id = parts[3]
        
        if str(inter.author.id) != str(owner_id):
            return await inter.send("❌ Bạn không thể trả lời thay cho người khác!", ephemeral=True)

        if is_true:
            await add_money(inter.author.id, 25000)
            res_emb = disnake.Embed(
                title="✅ CHÍNH XÁC!",
                description=f"Đáp án: **{answer}**\nBạn nhận được **25,000 <:kcoin:1483904043553263717>**!",
                color=0x2ecc71
            )
        else:
            res_emb = disnake.Embed(
                title="❌ SAI RỒI!",
                
                color=0xe74c3c
            )
        await inter.response.edit_message(embed=res_emb, view=None)

    elif cid.startswith("cf_"):
        await inter.response.defer()

        parts = cid.split("_")
        if len(parts) < 4: return
        
        _, chon, tiền, boss = parts
        tiền = int(tiền)
        
        if str(inter.author.id) != str(boss): 
            return await inter.followup.send("❌ Đây không phải lượt của bạn!", ephemeral=True)
            
        user_money = await get_balance(inter.author.id)
        if user_money < tiền:
            return await inter.edit_original_response(content=f"❌ Bạn không đủ tiền cược! (Hiện có: {int(user_money):,} <:kcoin:1483904043553263717>)", embed=None, view=None)
            
        
        res = random.choice(["Ngửa", "Úp"])
        
        
        if res == chon:
            await add_money(inter.author.id, tiền)
            msg = f"🪙 Kết quả là: **{res}**\n🎉 Chúc mừng! Bạn đã thắng **{tiền:,} <:kcoin:1483904043553263717>**"
            color = 0x2ecc71 
        else:
            await add_money(inter.author.id, -tiền)
            msg = f"🪙 Kết quả là: **{res}**\n💸 Tiếc quá! Bạn đã thua **{tiền:,} <:kcoin:1483904043553263717>**"
            color = 0xe74c3c 
            
        
        new_bal = await get_balance(inter.author.id)
        
        emb = disnake.Embed(
            title="<a:co1213in:1484194133638643823> KẾT QUẢ COINFLIP", 
            description=f"{msg}\n\n<a:bag:1483910381549125723> Số dư hiện tại: **{int(new_bal):,} <:kcoin:1483904043553263717>**", 
            color=color
        )
        emb.set_footer(text=f"Người chơi: {inter.author.display_name}")
        
        
        await inter.edit_original_response(content=None, embed=emb, view=None)

    
    elif cid == "shop_select":
        await inter.response.defer(ephemeral=True) 
        item_name = inter.values[0]
        price = SHOP_ITEMS.get(item_name, 0)
        uid_str = str(inter.author.id)
        
        user_money = await get_balance(inter.author.id)
        if user_money < price:
            return await inter.edit_original_response(content=f"❌ Bạn không đủ tiền để mua **{item_name}**!")

        await add_money(inter.author.id, -int(price))

        res = supabase.table("users_data").select("inventory").eq("user_id", uid_str).execute()
        
        if not res.data:
            inventory = {item_name: 1}
            supabase.table("users_data").insert({"user_id": uid_str, "inventory": inventory}).execute()
        else:
            inventory = res.data[0].get("inventory", {})
            if inventory is None: inventory = {}
            inventory[item_name] = inventory.get(item_name, 0) + 1
            supabase.table("users_data").update({"inventory": inventory}).eq("user_id", uid_str).execute()
        
        await inter.edit_original_response(content=f"✅ Bạn đã mua thành công **{item_name}** với giá `{price:,} <:kcoin:1483904043553263717>`!")

    elif cid.startswith("gift_select_"):
        await inter.response.defer(ephemeral=True) 
        target_id = cid.split("_")[2]
        item_name = inter.values[0] 
        uid_str = str(inter.author.id)

        res_sender = supabase.table("users_data").select("inventory").eq("user_id", uid_str).execute()
        inv_sender = res_sender.data[0].get("inventory", {})
        if inv_sender.get(item_name, 0) <= 0:
            return await inter.edit_original_response(content="❌ Bạn không còn món quà này!")

        inv_sender[item_name] -= 1
        supabase.table("users_data").update({"inventory": inv_sender}).eq("user_id", uid_str).execute()

        res_receiver = supabase.table("users_data").select("inventory").eq("user_id", target_id).execute()
        inv_receiver = (res_receiver.data[0].get("inventory", {}) if res_receiver.data else {}) or {}
        inv_receiver[item_name] = inv_receiver.get(item_name, 0) + 1
        supabase.table("users_data").upsert({"user_id": target_id, "inventory": inv_receiver}).execute()
        
        cp_id = f"{min(int(uid), int(target_id))}_{max(int(uid), int(target_id))}"
        bonus_points = GIFT_POINTS.get(item_name, 5) 
        
        res_cp = supabase.table("couples_data").select("points").eq("couple_id", cp_id).execute()
        if res_cp.data:
            current_points = res_cp.data[0].get("points") or 0
            new_points = current_points + bonus_points
            supabase.table("couples_data").update({"points": new_points}).eq("couple_id", cp_id).execute()

        emb = disnake.Embed(
            title="🎁 QUÀ TẶNG TÌNH YÊU", 
            description=f"❤️ {inter.author.mention} ❤️ đã tặng **{item_name}** cho <@{target_id}>!", 
            color=0xff73a1
        )
        emb.add_field(name="Điểm thân mật", value=f"✨ `+{bonus_points}` điểm", inline=True)
        emb.set_footer(text=f"Giao dịch thành công lúc {datetime.now().strftime('%H:%M')}")
        
        await inter.edit_original_response(content=None, embed=emb)


  
@tasks.loop(minutes=5)
async def voice_check_task(): 
    for guild in bot.guilds:
        afk_channel_id = guild.afk_channel.id if guild.afk_channel else None
        
        for vc in guild.voice_channels:
            if afk_channel_id and vc.id == afk_channel_id:
                continue
                
            for member in vc.members:
                if not member.bot and member.voice and not member.voice.self_deaf:
                    uid_str = str(member.id)
                    
                    
                    res = supabase.table("users_data").select("voice_time").eq("user_id", uid_str).execute()
                    
                    if res.data:
                        current_voice_time = res.data[0].get("voice_time") if res.data[0].get("voice_time") is not None else 0
                        new_time = current_voice_time + 5
                        supabase.table("users_data").update({"voice_time": new_time}).eq("user_id", uid_str).execute()
                    else:
                        
                        supabase.table("users_data").insert({"user_id": uid_str, "voice_time": 5}).execute()
@bot.event
async def on_ready():
    
    if not voice_check_task.is_running():
        voice_check_task.start()
    print(f"✅ Bot {bot.user} đã Online!")

bot.run(TOKEN)