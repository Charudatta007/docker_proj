#base 
FROM eclipse-temurin:21-jdk

#working dir
WORKDIR /app

#copy code to container
COPY . .

#complile code 
RUN javac main.java

#run

CMD ["java","main"]
