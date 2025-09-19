function sendBlogComment(blogid){
    var comment = $('#commentText').val();
    console.log(comment);
    var parentid = $('#parent_id').val();
    console.log(parentid);

    $.get('/blog/add_blog_comment',
        {
            blog_comment :comment,
            blog_id :blogid,
            parent_id :parentid
        }).then(
            res=>{
                console.log(res);
                location.reload();
            }
    );
}
function fillParentid(parentid) {
    $('#parent_id').val(parentid);
    document.getElementById('comment_form').scrollIntoView({behavior:'smooth'})
}


// تابع برای تنظیم تعداد اتاق خواب
function setBedrooms(bedrooms) {
    // تنظیم مقدار input مخفی
    document.getElementById('bedrooms').value = bedrooms;

    // به‌روزرسانی وضعیت دکمه‌های فعال
    document.querySelectorAll('.bed-btn').forEach(btn => {
        btn.classList.remove('active');
        if (btn.getAttribute('data-beds') === bedrooms || (bedrooms === '' && btn.getAttribute('data-beds') === 'any')) {
            btn.classList.add('active');
        }
    });
    // بدون ریلود خودکار
}

document.addEventListener('DOMContentLoaded', function() {

    // اشتراک‌گذاری
    const shareButtons = document.querySelectorAll('.share-property-btn');
    shareButtons.forEach(button => {
        button.addEventListener('click', function() {
            const url = this.getAttribute('data-property-url');
            navigator.clipboard.writeText(url).then(() => {
                alert('لینک ملک کپی شد!');
            });
        });
    });
});


