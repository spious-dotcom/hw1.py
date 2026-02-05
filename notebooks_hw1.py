{
  "metadata": {
    "kernelspec": {
      "name": "xpython",
      "display_name": "Python 3.13 (XPython)",
      "language": "python"
    },
    "language_info": {
      "file_extension": ".py",
      "mimetype": "text/x-python",
      "name": "python",
      "version": "3.13.1"
    }
  },
  "nbformat_minor": 5,
  "nbformat": 4,
  "cells": [
    {
      "id": "e3f96933-d92a-43fe-9cc6-da3492c61a9a",
      "cell_type": "code",
      "source": "#Safiya Pious, Homework 1: Numbers. A program that takes a value A and estimates the square root of A.\n\nimport math \n\ndef main ():\n    print (\"This program will solve for the square root of A using the secant method\")\n    a= int(input (\"What is the number for which you want to calculate the square root?\"))\n    b= int(input (\"How many iterations do you want to use?\"))\n    x0= a/5\n    x1= a/10\n    \n    for i in range (b): \n        aprox= x0- (x0**2-a)/(x0+x1)\n        print (i+1, aprox, abs (aprox-math.sqrt(a)))\n        x1=x0\n        x0=aprox\n\n    print (\"My guess for the square root of\", a, \"is\", aprox)\n    print (\"The difference between my guess and the real result is\", abs (aprox - math.sqrt(a)))\n\nmain()\n    ",
      "metadata": {
        "trusted": true
      },
      "outputs": [
        {
          "name": "stdout",
          "output_type": "stream",
          "text": "This program will solve for the square root of A using the secant method\n"
        },
        {
          "output_type": "stream",
          "name": "stdin",
          "text": "What is the number for which you want to calculate the square root? 16\nHow many iterations do you want to use? 10\n"
        },
        {
          "name": "stdout",
          "output_type": "stream",
          "text": "1 4.3999999999999995 0.39999999999999947\n2 3.957894736842105 0.04210526315789487\n3 3.997984886649874 0.00201511335012583\n4 4.000010664675927 1.0664675927252176e-05\n5 3.9999999973130103 2.6869897418180244e-09\n6 3.9999999999999964 3.552713678800501e-15\n7 4.0 0.0\n8 4.0 0.0\n9 4.0 0.0\n10 4.0 0.0\nMy guess for the square root of 16 is 4.0\nThe difference between my guess and the real result is 0.0\n"
        }
      ],
      "execution_count": 7
    }
  ]
}