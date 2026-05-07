# This is an auto-generated Django model module.
# You'll have to do the following manually to clean this up:
#   * Rearrange models' order
#   * Make sure each model has one field with primary_key=True
#   * Make sure each ForeignKey and OneToOneField has `on_delete` set to the desired behavior
#   * Remove `managed = False` lines if you wish to allow Django to create, modify, and delete the table
# Feel free to rename the models, but don't rename db_table values or field names.
from django.db import models


class Categories(models.Model):
    name = models.CharField(max_length=100, db_collation='Cyrillic_General_CI_AS', blank=True, null=True)
    description = models.TextField(db_collation='Cyrillic_General_CI_AS', blank=True, null=True)

    class Meta:
        db_table = 'categories'
        verbose_name = 'Категория'
        verbose_name_plural = 'Категории'

    def __str__(self):
        return self.name 


class EventCategory(models.Model):
    pk = models.CompositePrimaryKey('id_event', 'id_category')
    id_event = models.ForeignKey('Events', models.DO_NOTHING, db_column='id_event')
    id_category = models.ForeignKey(Categories, models.DO_NOTHING, db_column='id_category')

    class Meta:
        db_table = 'event_category'
        verbose_name = 'Категория события'
        verbose_name_plural = 'Категории событий'


class Events(models.Model):
    title = models.CharField(max_length=255, db_collation='Cyrillic_General_CI_AS')
    description = models.TextField(db_collation='Cyrillic_General_CI_AS', blank=True, null=True)
    date = models.DateField()
    location = models.CharField(max_length=100, db_collation='Cyrillic_General_CI_AS', blank=True, null=True)
    status = models.CharField(max_length=20, db_collation='Cyrillic_General_CI_AS', blank=True, null=True)
    created_at = models.DateTimeField(blank=True, null=True)
    update_at = models.DateTimeField(blank=True, null=True)

    class Meta:
        db_table = 'events'
        verbose_name = 'Событие'
        verbose_name_plural = 'События'

    def __str__(self):
        return self.title

class Users(models.Model):
    name = models.CharField(max_length=50, db_collation='Cyrillic_General_CI_AS', blank=True, null=True)
    email = models.CharField(max_length=100, db_collation='Cyrillic_General_CI_AS')
    password = models.CharField(max_length=255, db_collation='Cyrillic_General_CI_AS')
    role = models.IntegerField(blank=True, null=True)

    class Meta:
        db_table = 'users'
        verbose_name = 'Пользователь'
        verbose_name_plural = 'Пользователи'

    def __str__(self):
        return self.name or self.email
    
class EventScene(models.Model):
    event_id = models.IntegerField(verbose_name='ID мероприятия', null=True, blank=True)
    user_id = models.IntegerField(verbose_name='ID пользователя')
    scene_name = models.CharField(max_length=100, verbose_name='Название сцены', default='Моя сцена')
    scene_type = models.CharField(max_length=50, verbose_name='Тип сцены', default='wedding')
    scene_data = models.JSONField(verbose_name='Данные сцены', default=dict)
    room_data = models.JSONField(verbose_name='Данные комнаты', default=dict)
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата создания')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='Дата обновления')
    
    class Meta:
        db_table = 'event_scenes'
        verbose_name = '3D сцена мероприятия'
        verbose_name_plural = '3D сцены мероприятий'
    
    def __str__(self):
        return f'{self.scene_name} (пользователь {self.user_id})'