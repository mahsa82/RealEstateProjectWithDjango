from django.db.models import Count
from django.http import HttpResponse ,JsonResponse
from django.shortcuts import get_object_or_404
from django.views.generic import ListView, DetailView
from site_module.models import SiteSettings
from utils.http_service import get_client_ip
from .models import Blog, BlogComment, BlogVisit
import markdown
from django.utils.safestring import mark_safe
from django.contrib.auth.decorators import login_required

class BlogListView(ListView):
    model = Blog
    paginate_by = 6
    template_name = 'blog_list.html'

    def get_queryset(self):
        return Blog.objects.filter(is_active=True).order_by('-create_date')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        setting = SiteSettings.objects.filter(is_main_setting=True).first()
        query = self.get_queryset()

        context['site_setting'] = setting
        context['featured_post'] = query.first()
        context['secondary_posts'] = query[1:3]
        context["top_stories"] = Blog.objects.filter(is_special=True).order_by('-create_date')[:5]

        #  بیشترین بازدید
        trending = (
            Blog.objects.filter(is_active=True)
            .annotate(visit_count=Count('blogvisit'))
            .order_by('-visit_count')[:5]
        )
        context["trending"] = trending

        #  جدیدترین
        context["latest"] = query.order_by('-create_date')[:5]
        return context


class BlogDetailView(DetailView):
    model = Blog
    template_name = 'blog_detail.html'
    context_object_name = 'post'

    def get_queryset(self):
        return Blog.objects.filter(is_active=True)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        setting = SiteSettings.objects.filter(is_main_setting=True).first()
        blog = self.get_object()

        #  ثبت بازدید
        user_ip = get_client_ip(self.request)
        user_id = self.request.user.id if self.request.user.is_authenticated else None
        has_been_visited = BlogVisit.objects.filter(ip__iexact=user_ip, blog=blog).exists()
        if not has_been_visited:
            BlogVisit.objects.create(ip=user_ip, user_id=user_id, blog=blog)

        #  تبدیل محتوا به HTML با Markdown
        md = markdown.Markdown(extensions=['fenced_code', 'tables', 'toc'])
        html_content = md.convert(blog.content or "")
        context['post_content_html'] = mark_safe(html_content)
        context['post_toc'] = mark_safe(md.toc)

        context['site_setting'] = setting
        context['related_posts'] = (
            Blog.objects.filter(is_active=True)
            .exclude(pk=blog.pk)[:3]
        )
        context['comments'] = (
            BlogComment.objects.filter(blog_id=blog.id, parent=None)
            .order_by('-create_date')
            .prefetch_related('blogcomment_set')
        )
        return context


def add_blog_comment(request):
    if request.user.is_authenticated:
        blog_id = request.GET.get('blog_id')
        blog = get_object_or_404(Blog, id=blog_id)

        blog_comment = request.GET.get('blog_comment', '').strip()

        parent_id = request.GET.get('parent_id')
        parent_comment = None
        if parent_id and parent_id != "0":
            parent_comment = get_object_or_404(BlogComment, id=parent_id)

        BlogComment.objects.create(
            blog=blog,
            text=blog_comment,
            user=request.user,
            parent=parent_comment
        )
        return HttpResponse('response')

    return HttpResponse('unauthenticated', status=401)

@login_required
def like_comment(request, comment_id):
    comment = get_object_or_404(BlogComment, id=comment_id)
    user = request.user

    if user in comment.likes.all():
        comment.likes.remove(user)
        liked = False
    else:
        comment.likes.add(user)
        liked = True

    return JsonResponse({
        'liked': liked,
        'likes_count': comment.likes.count()
    })
