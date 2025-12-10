from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import HttpResponse, FileResponse
from .models import Document, AuditLog
from .forms import DocumentForm
from django.shortcuts import render, redirect

def get_client_ip(request):
    xff = request.META.get('HTTP_X_FORWARDED_FOR')
    if xff:
        return xff.split(',')[0].strip()
    return request.META.get('REMOTE_ADDR')

@login_required
def index(request):
    q = request.GET.get('q','')
    direction = request.GET.get('direction','')
    docs = Document.objects.all().order_by('-date')
    if q:
        docs = docs.filter(subject__icontains=q) | docs.filter(doc_number__icontains=q)
    if direction in ('in','out'):
        docs = docs.filter(direction=direction)
    return render(request,'docs/index.html',{'docs':docs,'q':q,'direction':direction})

@login_required
def add_document(request):
    if request.method == 'POST':
        form = DocumentForm(request.POST, request.FILES)
        if form.is_valid():
            doc = form.save(commit=False)
            doc.created_by = request.user
            doc.save()

            # audit log
            AuditLog.objects.create(
                user=request.user,
                action='create',
                ip_address=get_client_ip(request),
                object_repr=f"Document:{doc.id} {doc.subject}",
                extra=f"doc_number={doc.doc_number}"
            )

            messages.success(request, 'บันทึกเรียบร้อย')
            return redirect('index')
    else:
        form = DocumentForm()

    return render(request, 'docs/add_document.html', {'form': form})

@login_required
def view_document(request, pk):
    doc = get_object_or_404(Document, pk=pk)
    return render(request,'docs/view_document.html',{'doc':doc})

@login_required
def download_document(request, pk):
    doc = get_object_or_404(Document, pk=pk)
    if not doc.file:
        messages.warning(request,'ไม่มีไฟล์แนบ')
        return redirect('view_document', pk=pk)
    # log download
    AuditLog.objects.create(
        user=request.user, action='download',
        ip_address=get_client_ip(request),
        object_repr=f"Document:{doc.id} {doc.subject}",
        extra=f"filename={doc.file.name}"
    )
    response = FileResponse(doc.file.open('rb'), as_attachment=True, filename=doc.file.name.split('/')[-1])
    return response

@login_required
def delete_document(request, pk):
    doc = get_object_or_404(Document, pk=pk)
    if request.method == 'POST':
        doc_repr = f"Document:{doc.id} {doc.subject}"
        doc.delete()
        AuditLog.objects.create(
            user=request.user, action='delete',
            ip_address=get_client_ip(request),
            object_repr=doc_repr,
            extra=''
        )
        messages.success(request,'ลบเรียบร้อย')
        return redirect('index')
    return render(request,'docs/confirm_delete.html',{'doc':doc})
