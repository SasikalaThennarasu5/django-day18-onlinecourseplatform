# Online Course Platform

Django project scaffold containing:
- Models: Course, Module, Lesson, Instructor
- Module -> Course (FK), Lesson -> Module (FK)
- Instructors teach many courses (ManyToMany)
- HyperlinkedRelatedField for lessons inside modules
- Optimized retrieval using select_related for lessons

Run similarly as README in school_mgmt.
