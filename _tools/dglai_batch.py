#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Batch DGLAi lookups for the new word domains + the manners section.

Writes /tmp/dglai.json incrementally; safe to re-run (skips done concepts).
"""
import json, os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from dglai import autocomplete, entry

OUT = '/tmp/dglai.json'

DOMAINS = {
    'metiers': ('المهن', [
        ('enseignant', 'معلم'), ('médecin', 'طبيب'), ('agriculteur', 'فلاح'),
        ('menuisier', 'نجار'), ('boulanger', 'خباز'), ('forgeron', 'حداد'),
        ('artisan', 'صانع تقليدي'), ('policier', 'شرطي'), ('chauffeur', 'سائق'),
        ('commerçant', 'تاجر')]),
    'transport': ('وسائل النقل', [
        ('voiture', 'سيارة'), ('autobus', 'حافلة'), ('bicyclette', 'دراجة'),
        ('train', 'قطار'), ('avion', 'طائرة'), ('camion', 'شاحنة'),
        ('bateau', 'قارب'), ('moto', 'دراجة نارية'), ('gare', 'محطة'), ('route', 'طريق')]),
    'meteo': ('الطقس', [
        ('soleil', 'شمس'), ('pluie', 'مطر'), ('vent', 'ريح'), ('neige', 'ثلج'),
        ('nuage', 'سحاب'), ('chaleur', 'حرارة'), ('froid', 'برد'), ('orage', 'عاصفة'),
        ('brouillard', 'ضباب'), ('sécheresse', 'جفاف')]),
    'couleurs': ('الألوان', [
        ('blanc', 'أبيض'), ('noir', 'أسود'), ('rouge', 'أحمر'), ('vert', 'أخضر'),
        ('bleu', 'أزرق'), ('jaune', 'أصفر'), ('orange', 'برتقالي'), ('brun', 'بني'),
        ('gris', 'رمادي'), ('rose', 'وردي')]),
    'nombres': ('الأرقام', [
        ('un', 'واحد'), ('deux', 'اثنان'), ('trois', 'ثلاثة'), ('quatre', 'أربعة'),
        ('cinq', 'خمسة'), ('six', 'ستة'), ('sept', 'سبعة'), ('huit', 'ثمانية'),
        ('neuf', 'تسعة'), ('dix', 'عشرة')]),
    'jours': ('الأيام والشهور', [
        ('lundi', 'الاثنين'), ('mardi', 'الثلاثاء'), ('mercredi', 'الأربعاء'),
        ('jeudi', 'الخميس'), ('vendredi', 'الجمعة'), ('samedi', 'السبت'),
        ('dimanche', 'الأحد'), ('janvier', 'يناير'), ('février', 'فبراير'), ('mars', 'مارس')]),
    'ecolelieux': ('أماكن المدرسة', [
        ('classe', 'قسم'), ('bibliothèque', 'مكتبة'), ('cour', 'ساحة'),
        ('tableau', 'سبورة'), ('table', 'طاولة'), ('chaise', 'كرسي'),
        ('porte', 'باب'), ('terrain de sport', 'ملعب'), ('directeur', 'مدير'), ('élève', 'تلميذ')]),
    'vetements': ('الملابس', [
        ('chemise', 'قميص'), ('pantalon', 'سروال'), ('chaussure', 'حذاء'),
        ('manteau', 'معطف'), ('chapeau', 'قبعة'), ('chaussettes', 'جوارب'),
        ('ceinture', 'حزام'), ('écharpe', 'وشاح'), ('robe', 'فستان'), ('djellaba', 'جلابة')]),
    'sante': ('الصحة', [
        ('santé', 'صحة'), ('maladie', 'مرض'), ('médicament', 'دواء'), ('hôpital', 'مستشفى'),
        ('douleur', 'ألم'), ('fièvre', 'حمى'), ('médecin', 'طبيب'), ('infirmier', 'ممرض'),
        ('hygiène', 'نظافة'), ('repos', 'راحة')]),
    'sport': ('الرياضة', [
        ('sport', 'رياضة'), ('ballon', 'كرة'), ('course', 'جري'), ('natation', 'سباحة'),
        ('équipe', 'فريق'), ('joueur', 'لاعب'), ('match', 'مباراة'),
        ('entraînement', 'تدريب'), ('victoire', 'فوز'), ('stade', 'ملعب')]),
    'adab': ('آداب وأخلاق وتواصل', [
        ('bonjour', 'صباح الخير'), ('bonsoir', 'مساء الخير'), ('bienvenue', 'مرحبا'),
        ('merci', 'شكرا'), ("s'il te plaît", 'من فضلك'), ('pardon', 'عفوا'),
        ('au revoir', 'إلى اللقاء'), ('oui', 'نعم'), ('non', 'لا'),
        ('excuse-moi', 'اسمح لي'), ('bonne nuit', 'تصبح على خير'), ('salut', 'أهلا')]),
}

def load():
    if os.path.exists(OUT):
        return json.load(open(OUT))
    return {}

def save(d):
    json.dump(d, open(OUT, 'w'), ensure_ascii=False, indent=1)

def lookup(term, alt):
    for q in (term, alt):
        cands = autocomplete(q)
        if not cands:
            continue
        for c in cands[:2]:
            e = entry(c['id'], c['lexie'])
            if e and e.get('tif') and (e.get('ar') or e.get('fr')):
                return {'q': q, 'tif': e['tif'], 'lat': e['lat'], 'fr': e['fr'],
                        'ar': e['ar'], 'url': e['url']}
        time.sleep(0.2)
    return None

if __name__ == '__main__':
    data = load()
    budget = int(sys.argv[1]) if len(sys.argv) > 1 else 30
    done = 0
    for slug, (name, items) in DOMAINS.items():
        data.setdefault(slug, {})
        for fr, ar in items:
            key = fr
            if key in data[slug]:
                continue
            if done >= budget:
                save(data); print('budget reached'); raise SystemExit
            r = lookup(fr, ar)
            data[slug][key] = r or {'q': fr, 'failed': True}
            done += 1
            print(slug, fr, '->', (r or {}).get('tif', 'FAIL'), (r or {}).get('ar', ''))
    save(data)
    print('done, total domains', len(data))
