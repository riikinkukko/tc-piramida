from django.db import models
from django.shortcuts import render, redirect

class PhotoSet(models.Model):
    name = models.CharField(max_length=255)

class Photo(models.Model):
    photoset = models.ForeignKey(PhotoSet, on_delete=models.CASCADE)
    image = models.ImageField(upload_to='photos/')

class Block1(models.Model):
    inscription = models.CharField(max_length=255)
    image = models.ImageField(upload_to='block1/', null=True)

class Block2(models.Model):
    title = models.CharField(max_length=255, null=True)
    text = models.TextField(max_length=255, null=True)

class Block2_Images(models.Model):
    image = models.ImageField(upload_to='block2/', null=True)

class Block5_contacts(models.Model):
    text = models.CharField(max_length=255, null=True)
    telephone = models.CharField(max_length=255, null=True)

class Block5_messages(models.Model):
    message_name = models.CharField(max_length=255)
    message_email = models.CharField(max_length=255)
    message_subject = models.CharField(max_length=255)
    message_text = models.TextField()

class Block4(models.Model):
    name = models.CharField(max_length=255, null=True)
    timetable_weekday = models.CharField(max_length=255, null=True)
    timetable_saturday = models.CharField(max_length=255, null=True)
    timetable_sunday = models.CharField(max_length=255, null=True)
    image = models.ImageField(upload_to='block4/', null=True)
    link_to_site = models.CharField(max_length=600, null=True)
    telephone_number = models.CharField(max_length=255, null=True)
