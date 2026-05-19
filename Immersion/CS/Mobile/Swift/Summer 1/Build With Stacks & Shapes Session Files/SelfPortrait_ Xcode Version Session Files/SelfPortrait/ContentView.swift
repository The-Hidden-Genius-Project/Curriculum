//
//  ContentView.swift
//  SelfPortrait
//
//  Created by Cameron Warner on 5/11/26.
//

import SwiftUI

import SwiftUI

struct ContentView: View {
    var body: some View {
        ZStack {
            
            Color.teal //Background
            
            Circle() //Afro
                .foregroundStyle(Color.black)
                .frame(width: 950, height: 600)
                .offset(y: -200.0)
            
            Rectangle() //Face
                .foregroundColor(.brown)
//                .foregroundStyle(Color(
//                    CGColor(
//                        red: 92.0/250,
//                        green: 46.0/250,
//                        blue: 0.0/250,
//                        alpha: 0.8)))
                .frame(width: 80.0, height: 200.0)
                .offset(y: 200.0)
            
            Capsule() //Face: Glasses
                .foregroundColor(.brown)
//                .foregroundStyle(Color(
//                    CGColor(
//                        red: 92.0/250,
//                        green: 46.0/250,
//                        blue: 0.0/250,
//                        alpha: 0.8)))
                .frame(width: 250, height: 300)
            
            RoundedRectangle(cornerRadius: 70) //T-Shirt
                .foregroundStyle(Color.yellow)
                .frame(width: 350, height: 400)
                .offset(y: 400.0)
            
         Circle() //Afro Lining
                .trim(from: 0.5, to: 1.0)
                .foregroundStyle(.black)
                .frame(width: 250)
                .offset(y: -30)
            
            Section{ // Glasses
                Ellipse()
                    .foregroundStyle(.yellow)
                    .opacity(0.6)
                    .shadow(color: .yellow, radius: /*@START_MENU_TOKEN@*/10/*@END_MENU_TOKEN@*/)
                    .frame(width: 60, height: 60)
                    .offset(x: -60, y: 30)
                
                Divider()
                    .frame(width: 60, height: 60)
                    .offset(y: 30)

                Ellipse()
                    .foregroundStyle(.yellow)
                    .opacity(0.6)
                    .shadow(color: .yellow, radius: /*@START_MENU_TOKEN@*/10/*@END_MENU_TOKEN@*/)
                    .frame(width: 60, height: 60)
                    .offset(x: 60, y: 30)
            }


            
        }
    }
}

#Preview {
    ContentView()
}
