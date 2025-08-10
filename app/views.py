from django.contrib.auth import authenticate, login
from django.http import HttpResponse
from django.shortcuts import render, redirect, get_object_or_404
from .models import Photo, PhotoSet, Block1, Block5_messages, Block2_Images, Block2, Block5_contacts, Block4


def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('main')
        else:
            error_message = 'Неверные учетные данные. Попробуйте еще раз.'
    else:
        error_message = ''
    return render(request, 'app/login.html',
                  {'error_message': error_message}
                  )


def add_photoset(request):
    if request.user.username == 'admin' or request.user.username == 'piramida':
        if request.method == 'POST':
            name = request.POST.get('name')
            photoset = PhotoSet.objects.create(name=name)
            return redirect('edit_photoset', photoset_id=photoset.id)
        else:
            return render(request, 'app/add_photoset.html')
    else:
        return redirect('index')

def edit_photoset(request, photoset_id):
    photoset = PhotoSet.objects.get(pk=photoset_id)
    photos = Photo.objects.filter(photoset=photoset)
    if request.user.username == 'admin' or request.user.username == 'piramida':
        if request.method == 'POST':
            if "delete" in request.POST:
                PhotoSet.objects.filter(pk=photoset_id).delete()
                Photo.objects.filter(photoset=photoset).delete()
                return redirect('index')
            else:    
                for file in request.FILES.getlist('photos'):
                 Photo.objects.create(photoset=photoset, image=file)
                return redirect('index')
    return render(request, 'app/edit_photoset.html', {
            'photoset': photoset,
            'photos': photos,
    })


def index(request):
    # 1
    block_1_text = Block1.objects.get(id=1).inscription
    block_1_image = Block1.objects.get(id=1).image

    # 2
    block_2_images = Block2_Images.objects.all()
    block_2_text = Block2.objects.get(id=1).text
    block_2_title = Block2.objects.get(id=1).title

    # 3
    photosets = PhotoSet.objects.all()
    lst = []
    nmbr = [int(i) for i in range(0, 100, 2)]

    for n in photosets:
        photoset_name_current = n
        photos_current = Photo.objects.filter(photoset=n)
        lst.append(photoset_name_current)
        lst.append(photos_current)
    # 4

    markets = Block4.objects.all()

    # 5

    contacts = Block5_contacts.objects.all()

    if request.method == 'POST':
        message_name = request.POST.get('message_name')
        message_email = request.POST.get('message_email')
        message_subject = request.POST.get('message_subject')
        message_text = request.POST.get('message_text')

        Block5_messages.objects.create(message_text=message_text, message_name=message_name,
                                       message_subject=message_subject, message_email=message_email)

    return render(request, 'app/index.html', {
        'lst': lst,
        'nmbr': nmbr,
        'block_1_text': block_1_text,
        'block_1_image': block_1_image,
        'block_2_images': block_2_images,
        'block_2_text': block_2_text,
        'block_2_title': block_2_title,
        'contacts': contacts,
        'markets': markets,
    })


def block1_edit(request):
    if request.user.username == 'admin' or request.user.username == 'piramida':
        try:
            B = get_object_or_404(Block1, id=1)
            text_block1 = B.inscription
            image_block1 = B.image
            if request.method == 'POST':
                if 'image' in request.POST:
                    file = request.FILES.get('image_input')
                    B.image = file
                if 'text' in request.POST:
                    text = request.POST.get('text_input')
                    B.inscription = text
    
                B.save()
                return redirect('index')
    
            return render(request, 'app/block1_edit.html', {
                'image_block1': image_block1,
                'text_block1': text_block1
            })
        except:
            B = Block1.objects.create()
            if request.method == 'POST':
                if 'image' in request.POST:
                    file = request.FILES.get('image_input')
                    B.image = file
                if 'text' in request.POST:
                    text = request.POST.get('text_input')
                    B.inscription = text
            return render(request, 'app/block1_edit.html')
    else:
        return redirect('index')

def block2_edit(request):
    if request.user.username == 'admin' or request.user.username == 'piramida':
        images = Block2_Images.objects.all()
        B = Block2.objects.get(id=1)
        text_block2 = B.text
        title_block2 = B.title

        if request.method == 'POST':
            if 'add' in request.POST:
                title = request.POST.get('title')
                text = request.POST.get('text')
                image = request.FILES.get('image')

                if title != '':
                    B.title = title
                if text != '':
                    B.text = text
                if image:
                    ids = []
                    for img in images:
                        ids.append(img.id)
                    for i in range(1, len(ids) + 2):
                        if i not in ids:
                            Block2_Images.objects.create(id=i, image=image)
                B.save()

            for i in range(1, 11):
                if f'delete{i}' in request.POST:
                    Block2_Images.objects.filter(id=i).delete()
            return redirect('block2_edit')
        return render(request, 'app/block2_edit.html', {
            'images': images,
            'title_block2': title_block2,
            'text_block2': text_block2,
        })
    else:
        return redirect('index')

def block5_edit(request):
    if request.user.username == 'admin' or request.user.username == 'piramida':
        contacts = Block5_contacts.objects.all()
        if request.method == 'POST':
            if 'add' in request.POST:
                text = request.POST.get('text')
                telephone = request.POST.get('telephone')
                Block5_contacts.objects.create(text=text, telephone=telephone)
            for i in range(1, 30):
                if f'delete{i}' in request.POST:
                    Block5_contacts.objects.filter(id=i).delete()
            return redirect('index')

        return render(request, 'app/block5_edit.html', {
            'contacts': contacts,
        })
    else:
        return redirect('index')


def block4_edit(request):
    if request.user.username == 'admin' or request.user.username == 'piramida':
        markets = Block4.objects.all().order_by('id')

        if request.method == 'POST':
            if 'add' in request.POST:
                name = request.POST.get('name')
                timetable_weekday = request.POST.get('timetable_weekday')
                timetable_saturday = request.POST.get('timetable_saturday')
                timetable_sunday = request.POST.get('timetable_sunday')
                link_to_site = request.POST.get('link')
                contact = request.POST.get('contact')
                image = request.FILES.get('image_block4')
                print(image)
                for i in name, timetable_saturday, timetable_sunday, timetable_weekday, link_to_site:
                    if i == '' or not image:
                        error = 'Пожалуйста, заполните все поля корректно'
                        return render(request, 'app/block4_edit.html', {
                            'error': error
                        })

                Block4.objects.create(name=name, timetable_saturday=timetable_saturday,
                                      timetable_sunday=timetable_sunday, timetable_weekday=timetable_weekday,
                                      image=image, link_to_site=link_to_site, telephone_number=contact)

            for i in range(1, 30):
                if f'delete{i}' in request.POST:
                    Block4.objects.filter(id=i).delete()
        return render(request, 'app/block4_edit.html', {
            'markets': markets,
        })
    else:
        return redirect('index')
        
def main(request):
    if request.user.username == 'admin' or request.user.username == 'piramida':
        messages = Block5_messages.objects.all()[::-1]
        if request.method == "POST":
            if 'clear' in request.POST:
                Block5_messages.objects.all().delete()
            elif len(messages)>=1:
                for i in range(1, int(Block5_messages.objects.all().last().id)+1):
                    if f"del{i}" in request.POST:
                        Block5_messages.objects.filter(id=i).delete()
                        break
        return render(request, 'app/main.html', {'messages': messages})
    elif not request.user.is_authenticated:
        return redirect('login')
    else:
        return redirect('index')