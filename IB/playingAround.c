#include <stdio.h>

typedef struct {
    int AGE;
    char FULLNAME[100];
    char FIRSTNAME[50];
    char LASTNAME[50];
} Student;

Student make_student(int age, const char *fullname) {
    Student s = {.AGE = age};

    if (sscanf(fullname, "%49s %49s", s.FIRSTNAME, s.LASTNAME) != 2) return (Student){0};

    snprintf(s.FULLNAME, sizeof s.FULLNAME, "%s", fullname);

    return s;
}

int main(void) {
    Student Leon  = make_student(16, "Leon Pai");
    Student Ethan = make_student(16, "Ethan Huang");

    printf("%s's age is %d.\n", Leon.FIRSTNAME, Leon.AGE);
    printf("%s's age is %d.\n", Ethan.FIRSTNAME, Ethan.AGE);

    return 0;
}